// Exercise production setup/loop with real AccelStepper and simulated GPIO.
#include "../src/main.cpp"
#include <cstdio>
unsigned long clockUs=0, rising=0, lastHigh=0;
int level[17]={};
Port Serial;
Radio WiFi;
void advance(unsigned ms) {
  const auto until=clockUs+1000UL*ms;
  while(clockUs<until) { loop(); ++clockUs; }
}
int main(int argc,char**) {
  const bool held=argc>1;
  level[4]=held?LOW:HIGH;
  setup();
  advance(1499);
  assert(!rising && level[13]==HIGH);
  if (held) {
    level[4]=HIGH;
    advance(2500);
    assert(!rising && level[13]==HIGH);
    Serial.pending='s';
  }
  advance(1000);
  assert(rising>450 && rising<600);
  advance(1100);
  auto before=rising;
  advance(1000);
  assert(rising-before==1600);
  level[4]=LOW;
  advance(40);
  assert(level[13]==HIGH);
  before=rising;
  advance(2000);
  assert(rising==before);
  level[4]=HIGH;
  advance(50);
  level[4]=LOW;
  advance(100);
  assert(rising>before);
  Serial.pending='!';
  advance(100);
  assert(level[13]==HIGH);
  puts("PASS: startup, ramp, pulse timing, direction, pump off, pause and restart");
}
