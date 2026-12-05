#include <Arduino.h>
#include <WiFi.h>
#include <NetworkClientSecure.h>
#include <HTTPClient.h>
#include <cJSON.h>
#include <time.h>
#include <atomic>
#include "cloud_relay.h"
#include "light_control.h"
#include "ota_service.h"
#include "relay_ca.h"
#if __has_include("relay_secrets.h")
#include "relay_secrets.h"
#else
#include "relay_secrets.example.h"
#endif

namespace {
constexpr char relayURL[]="https://graves.rollerfeet.com/api.php?action=bridge";
struct Snapshot { char json[384]; uint32_t capturedAt; };
struct Command { char id[25]; char action[16]; uint32_t value; uint32_t receivedAt; };
struct Ack { char id[25]; bool ok; };
QueueHandle_t snapshots=nullptr, commands=nullptr, acknowledgements=nullptr;
std::atomic<uint32_t> lastSuccess{0};
std::atomic<int> lastHttp{0};
bool enabled=false;

// HTTPClient decodes chunked responses into this fixed buffer. Oversized
// responses fail rather than allocating an unbounded String on the controller.
class ReplyBuffer : public Stream {
 public:
  char bytes[2048]{}; size_t count=0;
  size_t write(uint8_t b) override { return write(&b,1); }
  size_t write(const uint8_t *b,size_t n) override {
    if(n>sizeof(bytes)-1-count) return 0;
    memcpy(bytes+count,b,n); count+=n; bytes[count]=0; return n;
  }
  int available() override { return 0; }
  int read() override { return -1; }
  int peek() override { return -1; }
  void flush() override {}
};

bool parseCommand(const cJSON *reply, Command &command) {
  const cJSON *c=cJSON_GetObjectItemCaseSensitive(reply,"command");
  if(!cJSON_IsObject(c)) return false;
  const cJSON *id=cJSON_GetObjectItemCaseSensitive(c,"id");
  const cJSON *action=cJSON_GetObjectItemCaseSensitive(c,"action");
  const cJSON *value=cJSON_GetObjectItemCaseSensitive(c,"value");
  if(!cJSON_IsString(id)||strlen(id->valuestring)!=24 ||
     !cJSON_IsString(action)||strlen(action->valuestring)>=sizeof(command.action) ||
     !cJSON_IsNumber(value)||value->valuedouble<0||value->valuedouble>600 ||
     value->valuedouble!=value->valueint) return false;
  for(const char *p=id->valuestring;*p;++p)
    if(!((*p>='0'&&*p<='9')||(*p>='a'&&*p<='f'))) return false;
  strcpy(command.id,id->valuestring); strcpy(command.action,action->valuestring);
  command.value=value->valueint; command.receivedAt=millis(); return true;
}

void relayWorker(void *) {
  Ack pending{};
  for(;;) {
    Snapshot snapshot{};
    if(WiFi.status()!=WL_CONNECTED || time(nullptr)<1735689600 ||
       xQueuePeek(snapshots,&snapshot,0)!=pdTRUE ||
       uint32_t(millis()-snapshot.capturedAt)>2000) {
      vTaskDelay(pdMS_TO_TICKS(500)); continue;
    }
    if(!pending.id[0]) xQueueReceive(acknowledgements,&pending,0);
    char payload[512];
    if(pending.id[0]) snprintf(payload,sizeof(payload),
        "{\"state\":%s,\"ack\":{\"id\":\"%s\",\"ok\":%s}}",
        snapshot.json,pending.id,pending.ok?"true":"false");
    else snprintf(payload,sizeof(payload),"{\"state\":%s,\"ack\":null}",snapshot.json);
    NetworkClientSecure tls;
    tls.setCACert(relayRootCA); // Validate the CA chain AND the requested hostname.
    tls.setHandshakeTimeout(5);
    HTTPClient http;
    http.setConnectTimeout(4000); http.setTimeout(4000);
    http.setReuse(false); http.setFollowRedirects(HTTPC_DISABLE_FOLLOW_REDIRECTS);
    int result=-1;
    if(http.begin(tls,relayURL)) {
      http.addHeader("Authorization",String("Bearer ")+SECRET_RELAY_TOKEN);
      http.addHeader("Content-Type","application/json");
      result=http.POST(reinterpret_cast<uint8_t *>(payload),strlen(payload));
      if(result==200) {
        ReplyBuffer reply;
        const int length=http.getSize();
        if(length>=int(sizeof(reply.bytes)) || http.writeToStream(&reply)<0) result=-2;
        else {
          cJSON *json=cJSON_Parse(reply.bytes);
          const cJSON *field=json?cJSON_GetObjectItemCaseSensitive(json,"command"):nullptr;
          if(!json||(!cJSON_IsNull(field)&&!cJSON_IsObject(field))) result=-3;
          else {
            lastSuccess.store(millis()); pending.id[0]=0;
            Command command{};
            if(parseCommand(json,command)) xQueueSend(commands,&command,0);
          }
          cJSON_Delete(json);
        }
      }
      http.end();
    }
    lastHttp.store(result);
    vTaskDelay(pdMS_TO_TICKS(result==200?2000:5000));
  }
}
}

void beginCloudRelay() {
  if(strlen(SECRET_RELAY_TOKEN)<24) return;
  snapshots=xQueueCreate(1,sizeof(Snapshot));
  commands=xQueueCreate(1,sizeof(Command));
  acknowledgements=xQueueCreate(1,sizeof(Ack));
  if(!snapshots||!commands||!acknowledgements) return;
  // SNTP is asynchronous. TLS waits for a valid clock; no insecure fallback.
  configTime(0,0,"pool.ntp.org","time.google.com");
  enabled=xTaskCreate(relayWorker,"graves-https",12288,nullptr,1,nullptr)==pdPASS;
}

void serviceCloudRelay(uint32_t now) {
  if(!enabled) return;
  static char previousId[25]{};
  static bool previousResult=false;
  Command command{};
  const bool haveCommand=xQueueReceive(commands,&command,0)==pdTRUE;
  now=millis(); // Queue receive can follow a worker preemption after loop timestamp.
  Ack ack{};
  if(haveCommand) {
    const bool repeated=strcmp(previousId,command.id)==0;
    ack.ok=repeated?previousResult:
        uint32_t(now-command.receivedAt)<10000 && !networkUpdateBusy() &&
        applyLightCommand(command.action,command.value,now);
    strcpy(ack.id,command.id);
    strcpy(previousId,command.id); previousResult=ack.ok;
  }
  static uint32_t lastSnapshot=0;
  if(!haveCommand && lastSnapshot && uint32_t(now-lastSnapshot)<100) return;
  lastSnapshot=now;
  Snapshot snapshot{}; writeLightState(snapshot.json,sizeof(snapshot.json));
  snapshot.capturedAt=now; xQueueOverwrite(snapshots,&snapshot);
  // Publish resulting state before acknowledging its command.
  if(haveCommand) xQueueOverwrite(acknowledgements,&ack);
}
bool cloudRelayEnabled(){ return enabled; }
bool cloudRelayOnline(uint32_t now){
  const uint32_t last=lastSuccess.load();
  return enabled && last!=0 && uint32_t(now-last)<15000;
}
int cloudRelayHttpStatus(){ return lastHttp.load(); }
