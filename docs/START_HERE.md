# Orbit 03   /   PLA flexure table

See the [flexure animation](Flexure.gif) and [assembly drawing](Table.png). The 184 × 184 mm tray uses the existing V1/V2 desk hole pattern. The face of a 3.6 mm pad sits about 90 mm above the desk.

## Why the bed stays attached

Four M4 screws fix the outer perimeter to the tray. The perimeter, four flexible strips, middle carriage and central carrier print as one continuous part. The widely separated vertical strips in the top view bend sideways together. The horizontal pair lets the middle platform move the other way. A twist tries to stretch one strip and shorten its partner. Their separation gives resistance to that twist. The leaves are 16 mm tall and only 1.2 mm wide, so they resist vertical bending much more strongly than lateral bending. This is an elastic guide. Small rotations, tilt and deflection are possible.

Four M3 screws bolt the bed directly to the raised centre. Four more M3 screws hold two adjustable side jaws. Two integral end stops keep the pad from walking off the ends. No tape, tube, separate suspension spring, slide lubricant or loose rim is needed. The jaws grip the foam sides. They do not latch over the abrasive face. Use downward contact and switch off before adjusting. A pad that lifts during a hand test is not secured adequately.

The bearing pushes against the centre bore. At normal height the frame clears the four overload stops by 1 mm, the bed clears the surrounding beams by 2 mm, and the bearing has 1.7 mm of clearance above it. Resting on the stops continuously causes rubbing. The stops are for occasional overload only. The bearing is not intended to carry your downward polishing force.

## What to print

Print the six designs in [Print](../hardware/Print/) at 100% scale, in their supplied orientations. Print four legs, two identical jaws and one each of everything else. Nine pieces in all. If you built V2, reuse the legs and the fitted cam with its bearing. Only print 01, 02, 03 and two copies of 04. The previous tray, deck and rim are replaced. The [Options](../hardware/Options/) files are alternatives. Do not print the STEP references as parts.

Use ordinary, unfilled PLA. Start with a 0.4 mm nozzle, 0.16–0.20 mm layers, five walls on thick sections and six solid top and bottom layers. Use about 35% infill and a solid cam. Print the frame flat. No internal supports between the beams. Preview every leaf in the slicer. Seek three continuous 0.40 mm lines or equivalent filled paths across each 1.2 mm leaf with no breaks or seams in the working length. Keep seams on the thick outer frame. Clear strings and first-layer flare. Reject damaged or warped leaves. Avoid forcing the frame off a hot bed. The small bearing shoulder overhang may need localized support inside the bore only. Clean its edge before fitting the bearing. Do not sand the leaves thinner.

## Nonprinted hardware

- Your NEMA 17 stepper, controller and DC supply. Assumed 31 × 31 mm M3 pattern, 22 mm pilot, 40 mm body, 5 mm D shaft projecting 20–24 mm above the mounting face. Assumed 4.5 mm flat-to-back thickness with the flat reaching down to 5.2 mm above that face. These dimensions remain unverified for your particular motor.
- One 6804-2RS sealed bearing, 20 × 32 × 7 mm. One DIN-style M3 hex nut about 5.5 mm across flats and 2.4 mm thick. One M3 × 10 mm flat-point socket set screw.
- Eight M3 × 12 socket cap screws for bed and jaws. Heads no larger than 5.5 mm diameter × 3 mm high. Four M4 × 25 socket cap screws for frame. Four M3 motor screws with heads up to 6 mm diameter, typically 8 mm long through the 4 mm floor. Check actual motor thread depth.
- Four M4 × 12 with sealing washers for the feet, four pan-head desk screws with washers appropriate for your desktop, M3 and M4 taps and neutral-cure sealant for fixed penetrations. Use corrosion-resistant fasteners where practical. Hardware is not printed.

## Fit checks

[Download the fit gauges](../hardware/Fit/).

Keep the same slicer settings throughout. If reusing a working V2 cam you can skip the shaft and journal gauges. The shaft gauge has a small round marker hole. From that end, A, B and C give 0.10, 0.20 and 0.35 mm extra across the D profile. Choose the closest sliding fit. Journal gauges 1, 2 and 3 are 19.75, 19.90 and 20.05 mm. Choose a snug hand fit inside the bearing that does not slip. Combine letter and number for one cam. B2 is standard. Check that the full cam slides to the intended depth. Do not hammer it on.

Try the Cup gauges on the bearing outer race before committing to the large frame. Choose the smallest that slides freely without binding. The standard frame is 32.4 mm. The optional 32.15 and 32.7 mm versions vary only that bore. Check actual frame fit too. If none fits, adjust the parameters in model.py. A loose fit adds play and a jammed fit can transmit thrust to the motor.

## Assembly order

1. Tap the four tray posts M4 to about 10 mm using a bottoming tap. Keep within the 11.5 mm pilot depth. Tap the eight holes in the centre carrier M3 while supporting the centre block directly from underneath. Never react tapping force through the leaves.
2. For a new build, tap the leg holes M4 and temporarily bolt them to the tray to mark the desk. The tray overhangs the feet. Remove it before fastening feet to the desk. Point both left tabs left and right tabs right. Nominal desk centres form a 154 × 110 mm rectangle. Leg centres are 110 × 110 mm. Reuse existing mounted feet if available.
3. Attach the motor from below and seal its stationary interface. Attach the tray to the legs through sealing washers, keeping the driver and wiring clear of the wet area. The 30 mm radius central dam surrounds the motor fasteners. Keep this area dry.
4. Insert the nut into the underside pocket of the cam. Its thread faces the shaft flat. Start the side set screw without obstructing the bore. Seat the bearing inner race against the cam shoulder. Slide the cam onto the D shaft. Use a temporary 1.2 mm shim between the cam and tray floor. Turn the flat toward the right so a straight hex key can reach over the tray lip. Snug the screw, remove the shim and turn by hand. The bearing bottom should be 15 mm above the motor face. Mark the shaft and cam so you can spot slip.
5. Set the offset toward the left. With the raised centre boss facing up, hold the outer frame aligned with the four posts. Move the centre 3 mm left and lower its underside pocket over the bearing. Never press the frame down to make it fit. Fasten the perimeter with the four M4 × 25 screws. Check the bed carrier floats clear of all four stop posts. The underside of the frame is 16.5 mm above the motor face.
6. Place the bed with the lowered shelves left and right. Bolt it through the four recessed holes near the ends using M3 × 12 screws. Add the jaws rounded side up to the two shelves. Use the other four M3 × 12 screws in the slots. Snug printed threads gently. The bed stays bolted in place during pad changes.
7. Open the jaws, centre the damp pad and close them evenly until the foam sides just compress. Tighten the four jaw screws. The evaluated width range is 49.6–54.4 mm, with 54.5 mm clear between the fixed end stops. The lips are 1.6–1.7 mm above the bed. Confirm the workpiece clears the lips and all screw heads under light pressure. Do not use a pad that buckles, slips or is too thin.

![Jaw cross section with screw seating](Jaw.png)

## First run and water

With power disconnected, move the centre slowly through an orbit. Check for rubbing, catching, lift or cracking and verify the arrow direction in the animation using a pencil line on the bed. Keep fingers out of the open leaf gaps. Run dry and unloaded at 20–30 rpm for a short trial. Stop, inspect roots, fasteners and shaft marks, then try light pressure on scrap. Try 60 rpm only after stable operation. Stop if the frame chatters, turns noticeably, hits stops continuously or shows whitening, cracks or permanent set.

The bed covers the central bore. The open frame drains to a shallow tray with a 4 mm lip. The mechanism is splash tolerant by design intent only. Leak-test fixed seals before applying power, use a few drops on the pad, keep liquid out of the motor well and blot runoff. Remove grit and dry after each session. Avoid soaking, heat and prolonged static deflection. For storage, releasing the frame from the eccentric lets the leaves return to neutral. Avoid operating unattended.

## Verification scope

Neutral_stage.step shows the relaxed frame without the drive. Drive_at_left.step shows the separately aligned eccentric group at the left travel extreme. The installed frame must flex by 3 mm. Overlaying the two rigid files without this displacement will show a false interference. The animation illustrates ideal motion and does not predict actual elastic response.

The model checks rigid carriage limits, overload clearance, jaw travel endpoints, tool and screw access. It does not simulate the loaded elastic system. A first-order fixed-guided beam estimate for 3 mm travel gives nominal surface strain 3 × thickness × travel / length². At 1.2 mm thickness and approximate spans of 109 and 80.5 mm that gives 0.091% and 0.167%. Local root strain, print defects, stiffness, fatigue in wet service, axial deflection and actual holding force have not been validated. No rated lifetime or safe load is claimed. See the [regeneration instructions](../README.md#regenerate-the-cad).
