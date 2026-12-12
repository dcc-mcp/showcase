"""Voxy pets in local space, facing -Y. Each builder returns joint pivots in metres."""
from math import pi, sin, cos
from shapes import Form


def eyes(f, x, y, z, radius, tilt):
    for s in (-1, 1):
        rot = (0, 0, tilt*s)
        f.ball("ivory", (s*x, y, z), (radius*1.12, .06, radius*1.22), rot)
        f.ball("plum", (s*(x-.009), y-.033, z), (radius, .065, radius*1.12), rot)
        f.ball("ivory", (s*x-.042, y-.092, z+.053), (.033, .014, .038), rot, n=16)
        f.ball("ivory", (s*x+.022, y-.098, z-.052), (.012, .009, .012), n=12)
        cx, cy = s*(x+.105), y+.050
        f.ball("blush", (cx, cy, z-.175), (.116, .048, .066), rot)
        for d in (-.028, .028):
            f.ball("coral", (cx+d, cy-.044+s*tilt*d, z-.175), (.009, .009, .029),
                   (0, .52, 0), n=12)


def classic():
    f = Form()
    f.box("cobalt", (0, .015, .83), (1.35, 1.02, 1.25), .215)
    f.box("signal", (0, -.30, .83), (1.36, .52, 1.26), .197)
    pivots = {"body": (0, 0, .82), "crown": (0, 0, 1.55)}
    for s, joint in [(-1, "paw.R"), (1, "paw.L")]:
        x = .267*s
        f.box("ivory", (x, -.526, .913), (.393, .178, .504), .086)
        f.ball("plum", (x-.038*s, -.621, .831), (.096, .042, .137))
        f.ball("ivory", (x-.038*s-.028, -.66, .894), (.029, .013, .032), n=16)
        f.line("plum", [(s*.135, -.638, 1.006), (s*.308, -.638, 1.102)], .023)
        f.ball("blush", (s*.4, -.557, .575), (.12, .029, .064))
        f.line("plum", [(s*.055*(1-cos(i*pi/12)), -.581, .645-.061*sin(i*pi/12))
                         for i in range(13)], .012)
        f.joint = joint
        pivots[joint] = (s*.603, -.176, .55)
        f.ball("milk", (s*.703, -.35, .381), (.165, .164, .175))
        f.joint = "body"
    f.joint = "crown"
    f.cutout("gold", (0, -.02, 1.544),
             [(-.202, 0), (.202, 0), (.26, .269), (.101, .164),
              (0, .336), (-.101, .164), (-.26, .269)], .193, .029, (0, -.11, 0))
    for x, z in [(-.25, 1.774), (0, 1.884), (.25, 1.831)]:
        f.ball("amber", (x, -.02, z), (.035,)*3, n=16)
    return f, pivots


def fold():
    f = Form()
    f.ball("milk", (0, 0, .741), (.817, .652, .713), n=48, taper=.115)
    eyes(f, .285, -.597, .861, .135, .34)
    f.ball("plum", (0, -.649, .675), (.068, .025, .056))
    f.ball("blush", (0, -.668, .656), (.043, .012, .027))
    pivots = {"body": (0, 0, .72), "tab.L": (.48, -.22, 1.25)}
    for s, joint in [(-1, "paw.R"), (1, "paw.L")]:
        f.ball("milk", (s*.292, -.155, .105), (.163, .178, .105))
        f.joint = joint
        pivots[joint] = (s*.65, -.216, .59)
        f.ball("milk", (s*.735, -.323, .417), (.157, .164, .151))
        f.joint = "body"
    f.joint = "tab.L"
    f.box("cobalt", (.682, -.236, 1.211), (.389, .18, .148), .043, (0, .798, 0))
    f.box("tabBack", (.597, -.265, 1.345), (.431, .191, .174), .068, (0, -.71, 0))
    f.box("tab", (.549, -.371, 1.352), (.517, .145, .22), .055, (0, -.71, 0))
    f.box("amber", (.489, -.452, 1.309), (.115, .052, .115), .015, (0, -.71, 0))
    return f, pivots


def chick():
    f = Form()
    f.ball("butter", (0, 0, .45), (.628, .565, .45), n=36, taper=.18)
    f.ball("gold", (0, .488, .394), (.224, .257, .184), (.52, 0, 0))
    pivots = {"body": (0, 0, .42), "head": (0, 0, .815), "headset.R": (-.556, 0, 1.14)}
    for s, joint in [(-1, "wing.R"), (1, "wing.L")]:
        for toe in (-1, 0, 1):
            f.ball("bill", (.339*s+.07*toe, -.405, .117), (.08, .136, .115 if toe else .149),
                   (-.3, .22*toe, 0), n=16)
        pivots[joint] = (s*.49, -.077, .697)
        f.joint = joint
        f.ball("gold", (s*.585, -.172, .537), (.145, .217, .267), (-.46, -.34*s, 0))
        f.joint = "body"
    f.joint = "head"
    f.ball("butter", (0, -.015, 1.033), (.572, .511, .482), n=40, taper=.09)
    eyes(f, .196, -.488, 1.077, .099, .34)
    f.ball("plum", (0, -.536, .933), (.108, .078, .086))
    f.ball("coral", (0, -.566, .905), (.094, .077, .051))
    f.ball("bill", (0, -.57, .966), (.145, .139, .048))
    f.line("ink", [(.57*cos(i*pi/32), 0, 1.05+.488*sin(i*pi/32)) for i in range(33)], .04)
    f.line("gold", [(.128*(1-i/28)*cos(.31*i-1.73), -.076,
                     1.613+.133*(1-i/28)*sin(.31*i-1.73)) for i in range(22)], .059)
    for s in (1, -1):
        if s < 0:
            f.joint = "headset.R"
        f.ball("ink", (s*.551, -.067, 1.119), (.108, .186, .196))
        f.ball("tabBack", (s*.61, -.073, 1.119), (.078, .145, .149))
        f.line("tab", [(s*.651, -.067-.142*cos(t), 1.119+.15*sin(t))
                       for t in (.88+i*.185 for i in range(26))], .038)
    return f, pivots


def crane():
    f = Form()
    f.cutout("paper", (0, 0, 0), [(-.339, .02), (-.187, -.319), (.257, .023),
             (.729, .259), (.172, .18), (-.137, .093), (-.419, .464),
             (-.651, .266), (-.431, .319)], .097, .006)
    f.cutout("amber", (-.528, -.054, .359), [(-.12, -.095), (.11, .105), (.08, -.038)], .018, 0)
    f.cutout("milk", (0, -.054, 0), [(-.19, -.315), (.257, .022), (-.133, .093)], .012, 0)
    f.disc("honey", (-.092, -.079, .038), .048, .036, .006, (pi/2, 0, 0))
    pivots = {"body": (0, 0, 0)}
    for s, joint, color in [(-1, "wing.R", "tab"), (1, "wing.L", "coral")]:
        pivots[joint] = (0, s*.06, .05)
        f.joint = joint
        f.cutout(color, (0, s*.06, .05), [(-.145, 0), (.264, -.028), (.58, .855)],
                 .029, .004, (-s*.83, s*.42, 0))
    return f, pivots
