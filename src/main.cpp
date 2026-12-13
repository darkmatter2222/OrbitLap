// OrbitLap on the ESP8266 separator controller. See docs/FIRMWARE.md.
#include <Arduino.h>
#include <ESP8266WiFi.h>
#include <AccelStepper.h>

namespace {
constexpr uint8_t STEP_PIN = 14, DIR_PIN = 12, ENABLE_PIN = 13;
constexpr uint8_t BUTTON_PIN = 4, PUMP_PIN = 5;
constexpr unsigned FULL_STEPS = 200, MICROSTEPS = 16;
constexpr unsigned TARGET_RPM = 30;
constexpr bool INVERT_DIRECTION = false;
constexpr uint32_t BOOT_MS = 1500, RAMP_MS = 2000, DEBOUNCE_MS = 30;
constexpr float TARGET_HZ = FULL_STEPS * MICROSTEPS * TARGET_RPM / 60.0f;
static_assert(TARGET_RPM > 0 && TARGET_RPM <= 60, "Choose 1 to 60 RPM");
static_assert(TARGET_HZ <= 3200, "Pulse rate exceeds OrbitLap profile");

AccelStepper motor(AccelStepper::DRIVER, STEP_PIN, DIR_PIN, 0, 0, false);
enum class State { Waiting, Running, Stopped };
State state = State::Waiting;
uint32_t since, changedAt, updatedAt;
bool rawPressed, pressed;

void stopMotor() {
  state = State::Stopped;
  motor.disableOutputs();
  motor.setCurrentPosition(0);
  digitalWrite(LED_BUILTIN, HIGH);
}

void startMotor(uint32_t now) {
  state = State::Running;
  since = updatedAt = now;
  motor.setCurrentPosition(0);
  motor.setSpeed(TARGET_HZ / 10);
  motor.enableOutputs();
  digitalWrite(LED_BUILTIN, LOW);
}

void output(uint8_t pin, uint8_t level) {
  digitalWrite(pin, level);
  pinMode(pin, OUTPUT);
}
}

void setup() {
  output(ENABLE_PIN, HIGH);
  output(PUMP_PIN, LOW);
  output(STEP_PIN, LOW);
  output(DIR_PIN, LOW);
  output(LED_BUILTIN, HIGH);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  motor.setEnablePin(ENABLE_PIN);
  motor.setPinsInverted(INVERT_DIRECTION, false, true);
  motor.setMinPulseWidth(3);
  motor.setMaxSpeed(TARGET_HZ);
  motor.disableOutputs();
  WiFi.persistent(false);
  WiFi.mode(WIFI_OFF);
  WiFi.forceSleepBegin();
  Serial.begin(115200);
  since = changedAt = millis();
  pressed = rawPressed = digitalRead(BUTTON_PIN) == LOW;
  if (pressed) stopMotor();
}

void loop() {
  const uint32_t now = millis();
  const bool down = digitalRead(BUTTON_PIN) == LOW;
  if (down != rawPressed) {
    rawPressed = down;
    changedAt = now;
  }
  if (pressed != down && now - changedAt >= DEBOUNCE_MS) {
    pressed = down;
    if (pressed) {
      if (state == State::Stopped) startMotor(now);
      else stopMotor();
    }
  }
  if (Serial.available()) {
    const int ch = Serial.read();
    if (ch == '!' || ch == 'x') stopMotor();
    if (ch == 's' && state == State::Stopped && !down) startMotor(now);
  }
  if (state == State::Waiting && !down && now - since >= BOOT_MS)
    startMotor(now);

  if (state == State::Running) {
    if (motor.speed() < TARGET_HZ && now - updatedAt >= 10) {
      updatedAt = now;
      const uint32_t elapsed = now - since;
      motor.setSpeed(elapsed >= RAMP_MS ? TARGET_HZ :
                     TARGET_HZ * (0.1f + 0.9f * elapsed / RAMP_MS));
    }
    // Bound the library's signed position counter during continuous operation.
    if (motor.runSpeed() && motor.currentPosition() >= 1000000L) {
      const float speed = motor.speed();
      motor.setCurrentPosition(0);
      motor.setSpeed(speed);
    }
  }
  yield();
}
