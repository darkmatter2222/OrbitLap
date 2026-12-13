# Install OrbitLap on a 4 MB NodeMCU ESP8266

Use the computer connected to the separator controller. This replaces its firmware with [OrbitLap 30 RPM](../../firmware/OrbitLap-NodeMCU-30rpm.bin). **The motor automatically starts on reset.** Disconnect the external motor and pump supply first. Use a USB data cable with the controller powered only by USB. Close serial monitors.

Download and extract the [complete repository](https://github.com/darkmatter2222/OrbitLap/archive/refs/heads/main.zip). Open PowerShell in the extracted folder containing platformio.ini. Python 3.10–3.12 with pip and venv is recommended. The script installs esptool 4.8.1 into a local virtual environment on first use. No PlatformIO build is needed.

1. Run `py -3 install/esp8266/install.py` to validate the image and list ports. If uncertain, compare the list with the controller unplugged and plugged in. Do not guess the port.
2. Replace COM5 below with the confirmed NodeMCU port. Run once and let the full 4 MB backup complete. This can take several minutes at 115200 baud.

```powershell
py -3 install/esp8266/install.py --port COM5 --flash
```

3. Look for **OrbitLap verified at 0x0**. Keep the printed backup path private. The original flash can contain Wi-Fi credentials. On failure leave the motor power disconnected and report the failed step. Do not erase the board or override a mismatch.
4. Disconnect USB before reconnecting the machine. For a stationary first boot hold D2 to ground while powering up, release it, and tap once to start. Otherwise the motor starts 1.5 seconds after setup and ramps to 30 RPM over two seconds. Check motion without a load. A tap stops the motor. See the [controller wiring and controls](../../docs/FIRMWARE.md).

On Linux or macOS use python3 in place of py -3 and the confirmed serial device path. The optional `--check` flag only hashes the local binary and never opens a port. The installer checks the chip and flash capacity. It cannot identify which of several compatible boards belongs to OrbitLap.

## Handoff for a local AI

Install OrbitLap on my USB-connected 4 MB NodeMCU ESP8266. Read this guide and use install.py from the repo root. Verify motor power is off and identify the board's port before flashing. Use the supplied image and preserve the verified backup locally. Never guess a port, force a mismatch, erase all flash or publish the backup. Report the port, chip, backup path and verification result. Leave motor power off for me to test.
