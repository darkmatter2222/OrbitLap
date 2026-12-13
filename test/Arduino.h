#pragma once
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
using std::min;
using std::max;
using boolean = bool;
constexpr int LOW=0, HIGH=1, OUTPUT=1, INPUT_PULLUP=2, LED_BUILTIN=2;
extern unsigned long clockUs, rising, lastHigh;
extern int level[17];
inline unsigned long micros() { return clockUs; }
inline uint32_t millis() { return clockUs/1000; }
inline void delayMicroseconds(unsigned us) { clockUs += us; }
inline void pinMode(int,int) {}
inline void yield() {}
inline int digitalRead(int pin) { return level[pin]; }
inline void digitalWrite(int pin,int value) {
  if (pin==5) assert(value==LOW);
  if (pin==14 && value!=level[14]) {
    if (value) {
      assert(level[13]==LOW && level[12]==HIGH);
      ++rising;
      lastHigh=clockUs;
    } else assert(clockUs-lastHigh>=3);
  }
  level[pin]=value;
}
template<typename T> inline T constrain(T v,T lo,T hi) { return min(max(v,lo),hi); }
struct Port {
  int pending=-1;
  void begin(int) {}
  bool available() { return pending>=0; }
  int read() { int ch=pending; pending=-1; return ch; }
};
extern Port Serial;
