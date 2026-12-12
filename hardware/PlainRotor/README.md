# OrbitLap V3 · One-piece rotor

This replaces the V3 cam and the entire 6804 bearing with one printed cam. It runs directly against the existing flexure pocket. Print **one** file. Keep the existing M3 nut, M3 × 10 flat-point set screw and 1.2 mm installation gap. No separate ring, spacer or flexure change is needed.

## Choose by the frame you already printed

| Frame pocket | First try, B shaft | Looser if tight |
| --- | --- | --- |
| 32.4 mm standard | [31.90 mm](Rotor_B_31p9.stl) | [31.65 mm](Rotor_B_31p65.stl) |
| 32.15 mm | [31.65 mm](Rotor_B_31p65.stl) | [31.40 mm](Rotor_B_31p4.stl) |
| 32.7 mm | [32.15 mm](Rotor_B_32p15.stl) | [31.90 mm](Rotor_B_31p9.stl) |

The letter matches the old shaft-fit letter. For example, a V3 B2 uses B. If your shaft needs A or C, choose the same diameter with that letter in this folder. A, B and C add 0.10, 0.20 and 0.35 mm across the nominal 5 mm D shaft. The old journal number no longer applies. The first choices leave about 0.25 mm radial clearance before print variation. Too much clearance can cause knocking and reduce actual travel.

## Install

1. Print flat as supplied with the rectangular nut pocket down. Use 0.16–0.20 mm layers, solid PLA and the same hole compensation as your earlier cam. Keep the bore and nut slot free of support. Trim seam bumps or first-layer flare without changing the circular profile.
2. Disconnect power. Remove the frame and the prior cam and bearing if installed. Check that the new rotor's wide top can turn in the underside recess by hand. Use a looser size if it binds. Avoid scaling the whole STL because that changes the shaft fit.
3. Slide the hex nut into the rectangular opening from below. Start the set screw through the side. Align it to the shaft flat. Put a temporary 1.2 mm shim between the rotor bottom and the tray floor, snug the screw and remove the shim. Keep the screw tip and shaft dry.
4. Apply a very thin film of grease explicitly compatible with PLA to the upper cylindrical contact surface only. Keep lubricant away from the polishing pad and grit. Point the offset left, shift the flexure centre 3 mm left, and lower the pocket over the rotor. Refasten the frame. At the specified height the top clears the shoulder by 1.7 mm unloaded and 0.7 mm at the stops.
5. Turn through a full revolution by hand. Try 20–30 rpm unloaded for 30 seconds, stop and check for heat, scoring, shavings, binding or shaft slip. Recheck after a short run on scrap. Stop if it rubs hard or develops heat. The 3 mm eccentric still commands a 6 mm orbit. Clearance and elastic deflection can reduce actual movement.

## Limits and source

The printed surface slides against the flexure. Wear can affect both pieces, including the larger frame. Endurance and lubricant compatibility have not been bench tested. The original bearing drive remains available for comparison. The main V3 STEP files depict that original drive.

Run `python hardware/PlainRotor/build.py` from the repo root with the project's CadQuery dependencies to regenerate only this folder's rotors. The STEP here is the standard B 31.90 mm part in print orientation.
