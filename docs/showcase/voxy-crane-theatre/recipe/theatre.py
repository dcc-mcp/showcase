"""The miniature proscenium and the three desks."""
from math import pi, sin, cos
from shapes import Form


def star(f, x, y, z, r, color):
    f.cutout(color, (x, y, z), [(r*cos(i*pi/4)*(.31 if i%2 else .72),
                r*sin(i*pi/4)*(.31 if i%2 else 1)) for i in range(8)], .026, 0)


def theatre():
    f = Form()
    f.box("midnight", (0, 2.64, 1.4), (15, .18, 9))
    # Circular scenery flats and gilt rails.
    for i, (radius, color) in enumerate([(3.54, "honey"), (3.45, "lagoon"), (3.24, "amber"),
                                          (3.205, "ink"), (2.99, "sky")]):
        f.disc(color, (0, 2.45-.07*i, .09), radius, .077, .018, (pi/2, 0, 0), n=128)
    for i in range(1, 32):
        t = i*pi/32
        f.ball("glow", (3.35*cos(t), 2.301, .09+3.35*sin(t)), (.037,)*3, n=12)
    for s in (-1, 1):
        for i, (x, z, r) in enumerate([(.72, 2.28, .09), (1.47, 1.94, .12),
                (1.82, 2.21, .047), (1.02, 2.719, .05), (2.51, 1.239, .126),
                (1.17, 1.427, .055), (.395, 2.787, .059), (2.35, 1.747, .049)]):
            star(f, x*s, 1.99, z-.175*(s+1)*(i%2), r, "glow" if i%2 else "mint")
        for k in range(6):
            f.ball("lagoon", (s*(.55+k*.472), 1.84, .28), (.63, .151, .54+.24*sin(3.75*k)))
            f.ball("sea", (s*(.53+k*.501), 1.591, .137), (.61, .158, .426+.12*cos(3.4*k)))
        # A gathered curtain with a double gold tieback.
        for j in range(7):
            path = [(s*(3.31+.244*j-.124*(z-1.43)**2), 1.21-.094*(j%2), z)
                    for z in (i*.25-.5 for i in range(20))]
            f.line(["velvet", "rose", "velvet", "shade"][j%4], path, .199, False, 16)
        for z in (1.23, 1.315):
            f.line("amber", [(3.136*s, 1.25, z), (3.177*s, .995, z), (3.52*s, .902, z-.08),
                             (4.689*s, .89, z-.164)], .036)
        f.disc("gold", (s*3.18, .902, 1.02), .095, .29, .009, top=.036)
        f.ball("amber", (s*3.18, .902, 1.19), (.078,)*3)
    for z, r, h, key in [(-.52, 4.115, .41, "ink"), (-.327, 4.16, .065, "amber"),
                          (-.204, 4.128, .195, "lagoon"), (-.11, 4.172, .055, "gold"),
                          (-.051, 4.138, .1, "paper")]:
        f.disc(key, (0, 1.98, z), r, h, .019, n=128)
    for i in range(-12, 13):
        a = .067*i
        f.ball("glow", (4.131*sin(a), 1.98-4.131*cos(a), -.21), (.041,)*3, n=12)
    for x, y, r, color in [(-1.939, .015, 1, "signal"), (0, -.426, .892, "gold"),
                             (1.939, .015, 1, "tab")]:
        f.disc(color, (x, y, .034), r, .073, .023, n=80)
        f.disc("milk", (x, y, .074), r-.046, .027, .009, n=80)
    # Keyboard and debug link.
    f.box("ink", (-1.927, -.845, .132), (1.038, .385, .104), .042)
    for i in range(10):
        for j in range(3):
            key = "coral" if i == j == 0 else ("tab" if i%4==1 else "ivory")
            f.box(key, (-2.35+i*.094, -.95+j*.105, .201), (.082, .089, .041), .009)
    f.line("ink", [(-2.422, -.791, .142), (-2.728, -.794, .151),
                   (-2.865, -.603, .264), (-2.891, -.313, .498), (-2.779, -.139, .578)], .02)
    for i in range(3):
        f.ball("mint", (-2.868, -.604+i*.154, .266+i*.112), (.047,)*3, n=12)
    # Spiral sketchbook with a crane study and a sharpened pencil.
    f.box("tabBack", (1.938, -.855, .118), (.88, .523, .106), .023)
    f.box("ivory", (1.938, -.855, .177), (.837, .485, .05), .011)
    for i in range(6):
        f.disc("amber", (1.558, -1.034+i*.071, .185), .037, .068, .004, (0, pi/2, 0), n=12)
    f.line("coral", [(1.718, -.771, .21), (1.786, -.709, .21), (1.902, -.911, .21),
                     (2.169, -.718, .21), (2.015, -.942, .21), (1.902, -.911, .21)], .011)
    f.disc("gold", (2.19, -1.021, .246), .046, .689, .005, (0, pi/2, 0), n=8)
    f.disc("blush", (2.573, -1.021, .246), .046, .1, .005, (0, pi/2, 0))
    f.disc("honey", (1.78, -1.021, .246), .046, .131, 0, (0, -pi/2, 0), top=.004)
    f.ball("ink", (1.714, -1.021, .246), (.013,)*3, n=12)
    f.box("ink", (0, -1.135, .154), (.423, .322, .17), .044)
    f.box("tabBack", (0, -1.135, .24), (.375, .288, .105), .04)
    f.line("mint", [(-.084, -1.122, .3), (-.025, -1.181, .3), (.093, -1.082, .3)], .016)
    return f
