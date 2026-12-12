"""One-piece replacement for the V3 cam and bearing. Dimensions in mm, Z0 at motor face."""
from pathlib import Path
import cadquery as cq

OUT = Path(__file__).resolve().parent
SHAFT = 5.0
FLAT_TO_BACK = 4.5
OFFSET = 3.0
SIZES = (31.4, 31.65, 31.9, 32.15)
FITS = dict(A=0.10, B=0.20, C=0.35)


def shaft(clearance):
    bore = cq.Workplane("XY", origin=(0, 0, 4)).circle((SHAFT + clearance)/2).extrude(20)
    flat = FLAT_TO_BACK - SHAFT/2 + clearance/2
    return bore.cut(cq.Workplane("XY").box(10, 12, 24).translate((flat+5, 0, 13)))


def cam(diameter, clearance):
    # Narrow foot clears motor screws. A gradual flare prints with the nut slot down.
    r = diameter/2
    section = [(0,5.2),(13.6,5.2),(14,5.6),(14,8.1),
               (r,10.45),(r,21.5),(r-.5,22),(0,22)]
    body = cq.Workplane("XZ").polyline(section).close().revolve().translate((-OFFSET,0,0))
    # Same bottom-loaded hex nut and side access as the original V3 cam.
    nut = cq.Workplane("XY").box(2.85,5.95,9.05).translate((7,0,9.475))
    access = cq.Workplane("YZ",origin=(0,0,10.65)).circle(1.85).extrude(18)
    return body.cut(shaft(clearance)).cut(nut).cut(access)


def build():
    for letter, clearance in FITS.items():
        for size in SIZES:
            part = cam(size,clearance)
            assert part.val().isValid() and len(part.solids().vals()) == 1
            name = f"Rotor_{letter}_{str(size).replace('.', 'p')}"
            solid = part.translate((0,0,-5.2))
            cq.exporters.export(solid,str(OUT/(name+'.stl')),tolerance=.012,angularTolerance=.055)
            if letter=='B' and size==31.9:
                cq.exporters.export(solid,str(OUT/(name+'.step')))


if __name__ == '__main__':
    build()
