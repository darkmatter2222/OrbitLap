#pragma once
constexpr int WIFI_OFF=0;
struct Radio {
  void persistent(bool) {}
  void mode(int) {}
  void forceSleepBegin() {}
};
extern Radio WiFi;
