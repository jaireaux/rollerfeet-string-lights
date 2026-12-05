#pragma once
#include <stdint.h>
void beginCloudRelay();
void serviceCloudRelay(uint32_t now);
bool cloudRelayEnabled();
bool cloudRelayOnline(uint32_t now);
int cloudRelayHttpStatus();
