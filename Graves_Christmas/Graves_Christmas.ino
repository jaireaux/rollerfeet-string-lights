#include "version.h"
#define FASTLED_INTERNAL
#include <FastLED.h>
#include "animation_clock.h"
#include "ota_service.h"
#include "light_control.h"
#include "cloud_relay.h"
#include <stdio.h>
#include <string.h>

// Both profiles use the current 150-pixel string.
#ifndef HOLIDAY_LIGHTS_PRODUCTION
#define HOLIDAY_LIGHTS_PRODUCTION 0 // Set to 1 for the outdoor production display.
#endif
constexpr uint16_t developmentPixelCount = 150;
constexpr uint16_t productionPixelCount = 150;
constexpr uint16_t pixelCount = HOLIDAY_LIGHTS_PRODUCTION
    ? productionPixelCount : developmentPixelCount;

// ESP32-WROOM: GPIO18 through the 74AHCT125, WS2811 RGB.
constexpr uint8_t ledDataPin = 18;
constexpr uint8_t outputBrightness = 200; // Upper brightness limit for the effect.
static_assert(pixelCount > 0 && outputBrightness > 0, "Status output needs pixels and brightness");
constexpr uint16_t skippedPixelBegin = 210;
constexpr uint16_t skippedPixelEnd = 252; // Exclusive; fixed physical connecting section.

// One runtime for every animation; effect speeds remain independent.
constexpr uint32_t animationDurationMs = 180000;

// Scheduling and visual motion are separate settings.
constexpr uint32_t throbPeriodMs = 3000;
constexpr uint32_t alternatingColorStepMs = 1000;
constexpr uint8_t throbMinBrightness = 10;

CRGB pixels[pixelCount];
CRGB displayedPixels[pixelCount];
uint8_t animationBrightness = outputBrightness;
StatusPixel displayedStatus = {false, 0, 0, 0};
AnimationClock animationClock;

uint8_t renderChristmasGlow(uint32_t);
uint8_t renderPeppermint(uint32_t);
uint8_t renderWinterTide(uint32_t);
uint8_t renderShootingStars(uint32_t);
uint8_t renderTwinklingTree(uint32_t);
uint8_t renderGoldenGlow(uint32_t);
void updateAnimation(uint32_t now);
void sendCurrentFrame(uint32_t now);
void refreshStatusFrame(uint32_t now);
constexpr uint8_t modePin=32, lightsPin=33, statusPin=25;
bool hardwareEnabled=false;
bool modeRaw=HIGH, modeStable=HIGH, switchRaw=HIGH, switchStable=HIGH;
uint32_t modeChanged=0, switchChanged=0;

struct Animation {
  const char *name;
  uint32_t frameIntervalMs;
  uint8_t (*render)(uint32_t elapsedMs);
};

// Six Christmas adaptations; independent of the original display.
const Animation animations[] = {
  {"Christmas Glow", 30, renderChristmasGlow},
  {"Winter Tide", 30, renderWinterTide},
  {"Peppermint", 30, renderPeppermint},
  {"Shooting Stars", 30, renderShootingStars},
  {"Twinkling Tree", 30, renderTwinklingTree},
  {"Golden Glow", 30, renderGoldenGlow},
};
constexpr uint8_t animationCount = sizeof(animations) / sizeof(animations[0]);
uint8_t currentAnimationIndex = 0;

// The web controls expose every completed effect without changing the preview default.
const Animation allAnimations[] = {
  {"Christmas Glow", 30, renderChristmasGlow},
  {"Winter Tide", 30, renderWinterTide},
  {"Peppermint", 30, renderPeppermint},
  {"Shooting Stars", 30, renderShootingStars},
  {"Twinkling Tree", 30, renderTwinklingTree},
  {"Golden Glow", 30, renderGoldenGlow},
};
constexpr uint8_t allAnimationCount = sizeof(allAnimations) / sizeof(allAnimations[0]);
const Animation previewAnimations[] = {
  {"Twinkling Tree", 30, renderTwinklingTree},
  {"Golden Glow", 30, renderGoldenGlow}
};
constexpr uint8_t previewAnimationCount = 2;
bool lightsEnabled = true, automaticCycling = true;
bool fullPlaylist = true;
bool showPlaylist = false; // Legacy state flag retained for API compatibility.
uint8_t brightnessPercent = 100, manualAnimationIndex = 0;
uint32_t runtimeDurationMs = animationDurationMs;

const Animation &selectedAnimation() {
  if (!automaticCycling) return allAnimations[manualAnimationIndex];
  return fullPlaylist ? allAnimations[currentAnimationIndex] : previewAnimations[currentAnimationIndex];
}
uint8_t selectedAnimationId() {
  const char *name = selectedAnimation().name;
  for (uint8_t i = 0; i < allAnimationCount; ++i)
    if (strcmp(name, allAnimations[i].name) == 0) return i;
  return 2;
}

// Commands are validated before any state changes. Values are bounded at the firmware.
bool applyLightCommand(const char *action, uint32_t value, uint32_t now) {
  if (!action || networkUpdateBusy()) return false;
  if (strcmp(action, "power") == 0 && value <= 1) lightsEnabled = value;
  else if (strcmp(action, "brightness") == 0 && value <= 100) brightnessPercent = value;
  else if (strcmp(action, "animation") == 0 && value < allAnimationCount) {
    manualAnimationIndex = value;
    fullPlaylist = true;
    showPlaylist = false; // Picking an effect resets the Christmas rotation countdown.
    currentAnimationIndex = value;
    automaticCycling = true;
    animationClock.start(now);
  } else if (strcmp(action, "auto") == 0 && value <= 1) {
    const uint8_t previous = selectedAnimationId();
    automaticCycling = value;
    manualAnimationIndex = previous;
    currentAnimationIndex = fullPlaylist ? previous : 0;
    if (!fullPlaylist) {
      for (uint8_t i = 0; i < previewAnimationCount; ++i)
        if (strcmp(previewAnimations[i].name, allAnimations[previous].name) == 0) currentAnimationIndex = i;
    }
    animationClock.start(now);
  } else if (strcmp(action, "playlist") == 0 && value <= 2) {
    fullPlaylist = value != 0;
    showPlaylist = false; // Legacy playlist 2 aliases the full Christmas rotation.
    automaticCycling = true;
    currentAnimationIndex = 0;
    animationClock.start(now);
  } else if (strcmp(action, "duration") == 0 && value >= 10 && value <= 600) {
    runtimeDurationMs = value * 1000;
    animationClock.start(now);
  } else if (strcmp(action, "next") == 0 && value == 1) {
    if (automaticCycling) currentAnimationIndex = (currentAnimationIndex + 1) %
        (fullPlaylist ? allAnimationCount : previewAnimationCount);
    else manualAnimationIndex = (manualAnimationIndex + 1) % allAnimationCount;
    animationClock.start(now);
  } else return false;
  updateAnimation(now);
  sendCurrentFrame(now); // Brightness/power must respond even between slow effect frames.
  return true;
}

void writeLightState(char *buffer, size_t capacity) {
  const uint32_t elapsed = millis() - animationClock.animationStartedAtMs;
  const uint32_t remaining = automaticCycling && elapsed < runtimeDurationMs ? runtimeDurationMs - elapsed : 0;
  snprintf(buffer, capacity,
      "{\"version\":\"" HOLIDAY_LIGHTS_VERSION "\",\"pixels\":%u,"
      "\"power\":%s,\"brightness\":%u,\"auto\":%s,\"playlist\":\"%s\","
      "\"duration\":%lu,\"animation\":%u,\"updating\":%s,\"remaining_ms\":%lu}",
      unsigned(pixelCount), (lightsEnabled && hardwareEnabled) ? "true" : "false", unsigned(brightnessPercent),
      automaticCycling ? "true" : "false", fullPlaylist ? (showPlaylist ? "show" : "all") : "preview",
      static_cast<unsigned long>(runtimeDurationMs / 1000), unsigned(selectedAnimationId()),
      networkUpdateBusy() ? "true" : "false", static_cast<unsigned long>(remaining));
}

void setup() {
  Serial.begin(115200);
  pinMode(modePin, INPUT_PULLUP); pinMode(lightsPin, INPUT_PULLUP);
  pinMode(statusPin, OUTPUT);
  modeRaw=modeStable=digitalRead(modePin);
  switchRaw=switchStable=digitalRead(lightsPin);
  hardwareEnabled=switchStable==LOW;
  FastLED.addLeds<WS2811, ledDataPin, RGB>(displayedPixels, pixelCount)
      .setCorrection(TypicalLEDStrip);
  FastLED.setBrightness(outputBrightness);
  animationClock.start(millis()); // Start after initialization, not before setup.
  Serial.println("Graves Christmas playlist starting:");
  Serial.println(selectedAnimation().name);
  setStatusFrameCallback(refreshStatusFrame);
  beginNetworkUpdates();
  beginCloudRelay();
}

void loop() {
  serviceNetworkUpdates(millis());
  const uint32_t now = millis();
  digitalWrite(statusPin, (now / 500) % 2);
  const bool mr=digitalRead(modePin), sr=digitalRead(lightsPin);
  if(mr!=modeRaw){ modeRaw=mr; modeChanged=now; }
  if(sr!=switchRaw){ switchRaw=sr; switchChanged=now; }
  if(modeStable!=modeRaw && uint32_t(now-modeChanged)>=40){
    modeStable=modeRaw;
    if(modeStable==LOW) applyLightCommand("next",1,now);
  }
  if(switchStable!=switchRaw && uint32_t(now-switchChanged)>=40){
    switchStable=switchRaw; hardwareEnabled=switchStable==LOW;
    if(hardwareEnabled) lightsEnabled=true;
    sendCurrentFrame(now);
  }
  if (takeAnimationRestartRequest()) animationClock.start(now);
  if (!networkUpdateBusy()) updateAnimation(now);
  refreshStatusFrame(now); // Status changes are independent of animation cadence.
  serviceCloudRelay(now);
}

void updateAnimation(uint32_t now) {
  if (automaticCycling && animationClock.finished(now, runtimeDurationMs)) {
    currentAnimationIndex = (currentAnimationIndex + 1) % (fullPlaylist ? allAnimationCount : previewAnimationCount);
    animationClock.start(now);
    Serial.println(selectedAnimation().name);
  }
  const Animation &animation = selectedAnimation();
  uint32_t elapsedMs;
  if (!animationClock.frameDue(now, animation.frameIntervalMs, elapsedMs)) {
    return;
  }
  animationBrightness = animation.render(elapsedMs);
  // applySkippedPixels(); // Blackout disabled until the outdoor layout is finalized.
  sendCurrentFrame(now);
}

void sendCurrentFrame(uint32_t now) {
  // Keep the animation buffer intact. Scale its brightness before adding status,
  // so a low Throb brightness cannot make the indicator unreadably dim.
  for (uint16_t i = 0; i < pixelCount; ++i) {
    displayedPixels[i] = CRGB(uint32_t(pixels[i].r) * animationBrightness * (lightsEnabled && hardwareEnabled ? brightnessPercent : 0) / (outputBrightness * 100u),
                             uint32_t(pixels[i].g) * animationBrightness * (lightsEnabled && hardwareEnabled ? brightnessPercent : 0) / (outputBrightness * 100u),
                             uint32_t(pixels[i].b) * animationBrightness * (lightsEnabled && hardwareEnabled ? brightnessPercent : 0) / (outputBrightness * 100u));
  }
  displayedStatus = networkStatusPixel(now);

  FastLED.setBrightness(outputBrightness);
  FastLED.show(); // One output path for animation frames and status callbacks.
}

void refreshStatusFrame(uint32_t now) {
  const StatusPixel status = networkStatusPixel(now);
  if (status.active != displayedStatus.active ||
      (status.active && (status.r != displayedStatus.r || status.g != displayedStatus.g ||
                        status.b != displayedStatus.b))) sendCurrentFrame(now);
}
