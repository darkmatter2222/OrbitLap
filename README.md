# OrbitLap

A desk-mounted orbital polisher for 2-inch Micro-Mesh pads. One NEMA 17 stepper moves the pad in a **6 mm circle** while a printed PLA flexure guides the bed and resists rotation.

**V3 prototype** · 184 × 184 mm footprint · 9 printed pieces · [printed rotor](hardware/PlainRotor/) or 1 sealed bearing

[Download the project ZIP](https://github.com/darkmatter2222/OrbitLap/archive/refs/heads/main.zip) · [Assembly guide and hardware list](docs/START_HERE.md) · [Fit gauges](hardware/Fit/) · [Print files](hardware/Print/)

![Assembled OrbitLap and exploded view of the clamped pad and bolted bed](docs/Table.png)

## Automatic motor control

[Install on your NodeMCU over USB](install/esp8266/) using the prebuilt firmware with automatic backup and verification.

[Flash the NodeMCU ESP8266](docs/FIRMWARE.md) using the [prebuilt binary](firmware/OrbitLap-NodeMCU-30rpm.bin) or open this folder in PlatformIO. The separator wiring is reused. **Power-up or reset starts motion automatically.** Hold D2 to ground during boot to stay stopped. Otherwise the controller waits 1.5 seconds after setup and ramps to 30 RPM in two seconds. Tap D2 to stop or restart. The former pump output stays low.

## Build without a purchased bearing

With the standard V3 flexure, print [one 31.90 mm rotor](hardware/PlainRotor/Rotor_B_31p9.stl) in place of part 05 and the 6804 bearing. It uses the same D shaft, nut and set screw. See the [rotor fit table and installation guide](hardware/PlainRotor/) for alternate sizes and the PLA wear tradeoff. All other printed parts stay the same.

## Start with the fit gauges

1. **Check the motor.** The model assumes a 5 mm D shaft, 4.5 mm from the flat to the opposite curve, and 20–24 mm projection. Check the [motor and fastener dimensions](docs/START_HERE.md#nonprinted-hardware) before buying hardware.
2. **Print the [small gauges](hardware/Fit/) first.** Match the shaft, the inner race of a 6804-2RS bearing and the outer race to your printer. The [fit instructions](docs/START_HERE.md#fit-checks) explain how to select one cam and one frame.
3. **Print the parts below.** Substitute a matching [alternate size](hardware/Options/) if the gauges call for it. Keep the same PLA and slicer settings. Inspect the 1.2 mm leaves in the slicer before starting the frame.
4. **Assemble and test dry.** Follow the [assembly order](docs/START_HERE.md#assembly-order). Start unloaded at 20–30 rpm. After checking for rubbing, lift and twist, try light pressure on scrap.

| Printed part | Quantity | Function |
| --- | ---: | --- |
| [Tray](hardware/Print/01_tray.stl) | 1 | Mounts the motor and collects drips |
| [Flexure frame](hardware/Print/02_flexure_32p4.stl) | 1 | Guides the bed along two axes |
| [Pad bed](hardware/Print/03_pad_bed.stl) | 1 | Bolts to the centre platform |
| [Side jaw](hardware/Print/04_jaw_print_two.stl) | 2 | Grips the foam without covering its face |
| [Eccentric cam](hardware/Print/05_cam_B2.stl) | 1 | Offsets the bearing by 3 mm |
| [Desk leg](hardware/Print/06_V1_leg_print_four.stl) | 4 | Secures the tray to the desk |

Already built V2? Keep the four legs, fitted cam and bearing. Print the tray, frame, bed and two jaws.

## How the table stays aligned

![Top view showing two pairs of printed leaves bending as the centre travels around the shaft](docs/Flexure.gif)

The coloured sections are one continuous print. Four screws anchor the perimeter. One pair of leaves bends left and right, and the second pair bends front to back. Twisting the bed would stretch one leaf and compress its partner. The leaves resist that motion while allowing the bearing to drive the centre around the shaft.

Four screws hold the bed to the platform. Another four let the jaws slide inward to grip the pad. The [jaw cross section](docs/Jaw.png) shows how the heads sit below the working surface.

## What has been checked

The CAD checks cover rigid clearances, tool access and jaw travel. The animation shows the intended path. **Physical endurance, wet operation and loaded motion remain unverified.** The bed may twist slightly under side pressure. The tray catches drips and has an open centre around the motor shaft. Dampen the pad sparingly, keep the motor well dry and stop if the leaves whiten, crack or rub.

## Regenerate the CAD

The ready-to-print files require no Python installation. To edit the geometry, use [model.py](hardware/model.py) with Python 3.12 and CadQuery 2.7.0 in a virtual environment. Run from the repository root. The script overwrites the generated STL and STEP files inside `hardware/`.

```sh
python -m pip install -r requirements.txt
python hardware/model.py
```

The [neutral stage](hardware/Neutral_stage.step) shows the relaxed flexure. The [drive](hardware/Drive_at_left.step) shows the bearing at its leftmost position. Move the centre of the flexure 3 mm left to represent that installed position. Overlaying the two rigid models without flexing the stage produces an apparent collision.
