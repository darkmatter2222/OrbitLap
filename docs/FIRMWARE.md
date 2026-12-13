# OrbitLap firmware for NodeMCU ESP8266

**The motor starts automatically after every power-up or reset**, including resets caused by flashing or opening a serial port. Disconnect motor power while flashing. With the controller powered by USB the code can already be at cruise when you restore motor power. For a smooth start, power both together or hold D2 through reset, release it and tap once when ready. Disconnect all power before touching the mechanism or motor wiring.

This build uses the [separator controller's pin assignments and driver profile](https://github.com/darkmatter2222/stepper_gold_sepperator/tree/aed8d99ecd6a583b26a420cfa835a7e8e65de595). It runs the eccentric continuously in one direction. Each shaft revolution moves the table through one orbit. The separator's rocking, resting and pump routines are omitted.

## Existing controller

Use the same NodeMCU ESP-12E and active-low STEP/DIR driver setup as the separator. Its hardware guide assumes an A4988. Check the carrier label before relying on that assumption.

| NodeMCU | GPIO | Signal |
| --- | --- | --- |
| D5 | 14 | STEP, at least 3 µs high |
| D6 | 12 | DIR, high while stepping by default |
| D7 | 13 | ENABLE, active low. Retain the 10 kΩ pull-up to 3.3 V during reset |
| D2 | 4 | Optional normally open button to GND with internal pull-up |
| D1 | 5 | Former pump control, driven low in setup and left low |

Keep the existing common ground, current limit appropriate to the motor, and physical 1/16 microstep wiring (A4988 MS1, MS2 and MS3 high). Leave the pump disconnected. See the [reference wiring](https://github.com/darkmatter2222/stepper_gold_sepperator/blob/aed8d99ecd6a583b26a420cfa835a7e8e65de595/docs/WIRING.md) for the existing controller.

## Flash the prebuilt image

Download [OrbitLap-NodeMCU-30rpm.bin](../firmware/OrbitLap-NodeMCU-30rpm.bin) for a **4 MB NodeMCU ESP8266**. In PowerShell, open the download folder and replace COM5 with your board's port. These commands assume a Windows Python installation with the py launcher.

```powershell
py -m pip install "esptool>=4.7,<5"
py -m esptool --chip esp8266 --port COM5 --baud 115200 write_flash 0x0 .\OrbitLap-NodeMCU-30rpm.bin
```

This is the full image at offset 0x0. It was built with Arduino CLI for esp8266:esp8266:nodemcuv2, Arduino ESP8266 core 3.1.2 and AccelStepper 1.64, using src/main.cpp beside an empty OrbitLap.ino. Its SHA-256 is `2fb62dfe4834007ff146584349042ecdc3449837c732822397ac1e00147b4d3c`. The image CRC and simulated commands were checked. The build has not been run on a physical controller.

## Flash from source

Open the project root containing [platformio.ini](../platformio.ini) in PlatformIO. Select the nodemcuv2 environment, connect the controller by USB and choose Upload. PlatformIO fetches AccelStepper 1.64. From a PlatformIO terminal the equivalent command is

```powershell
pio run -e nodemcuv2 -t upload
```

To select a port explicitly append `--upload-port COM5`, substituting your board's port. Uploading replaces the separator firmware on that board. Build without flashing using `pio run -e nodemcuv2`.

## Operation

- With D2 open, the firmware leaves the driver disabled for 1.5 seconds after setup, then ramps from 3 to 30 RPM over two seconds. It continues until stopped. No serial connection, Wi-Fi or switch is required.
- Hold D2 to GND during boot to inhibit autostart. Releasing the button leaves it stopped. Tap to run or stop. A tap during the initial delay cancels startup. The onboard LED lights while running.
- At 115200 baud, send `x` or `!` to disable the driver immediately and `s` to resume with a fresh ramp. A stop releases holding torque. A power cycle starts a new automatic cycle.
- Start with the deck unloaded and dry. Check that the eccentric moves freely. Stop after the first 30 seconds and check the plain rotor for heat, scoring or slip before continuing. Firmware has no stall or temperature feedback.

## Timing and checks

The default assumes 200 full steps/revolution × 16 microsteps × 30 RPM ÷ 60 = 1600 STEP pulses/s. This gives one orbit every two seconds if the motor follows the command. A different physical microstep setting changes shaft speed. Match FULL_STEPS and MICROSTEPS to the hardware in [src/main.cpp](../src/main.cpp). Edit TARGET_RPM there and rebuild to change speed. Actual speed depends on loop timing and motor load.

After the PlatformIO build, run these host checks from the root with a C++11 compiler. They use the actual AccelStepper source with simulated GPIO and time.

```sh
g++ -std=c++11 -Wall -Wextra -DARDUINO=100 -Itest -I.pio/libdeps/nodemcuv2/AccelStepper/src test/sim.cpp .pio/libdeps/nodemcuv2/AccelStepper/src/AccelStepper.cpp -o /tmp/orbit-sim
/tmp/orbit-sim
/tmp/orbit-sim held
```

The simulation checks the shipped 30 RPM settings. It does not measure hardware timing, friction or torque.
