"""Xiao C (voxy.c), in metres. Same six-joint rig and accessories for both cuts."""
from math import cos, sin, pi, hypot
import bmesh
from mathutils import Vector, Matrix
from shapes import Form, PALETTE

PALETTE.update(
    # The earpiece piping is a face set on the moulded shell, not a decal.
    indigo="393C62", pad="272942", piping="738F9C",
    cocoa="532918", chestnut="884827", espresso="321911", cream="FFF7E3",
    peach="FFAC73", apricot="ED8052", mouth="8A3C22", tangerine="F87929",
    custard="FFDF90", yolk="FFCA3E", down="FFCD38",
)
CUTS = {"standard": (1., 1.), "fit": (.85, .925)}
EAR_TILT = .743
ARC_RADIUS = .77
ARC_HALF_WIDTH = .073
ARC_GAP = .83
RELIEF = .006


def shell(f, side):
    """Elliptical ear cup. Angle zero faces the bill in each local tangent plane."""
    normal = Vector((side*cos(EAR_TILT), -sin(EAR_TILT), 0))
    front = Vector((-side*sin(EAR_TILT), -cos(EAR_TILT), 0))
    pivot = Vector((side*.536, -.114, 1.115))
    def point(r, t, depth):
        return pivot + normal*depth + front*(.189*r*cos(t)) + Vector((0, 0, .204*r*sin(t)))

    # Cross-section runs from the inner cushion to a rounded rim and domed face.
    profile = [(0., -.115), (.55, -.112), (.78, -.093), (.929, -.068), (.977, -.048),
               (.988, -.031), (.98, -.014), (.953, -.006), (.946, 0.), (.98, .013),
               (1., .034), (.993, .058), (.966, .076), (.928, .088), (.892, .095)]
    radii = [.865, .84, .824, .803, .77, .737, .716, .70, .675, .62, .52, .39, .23, 0.]
    profile += [(r, .098+.022*(1-(r/.865)**2)) for r in radii]

    def distance(r, t):
        a = min(t, 2*pi-t)
        return hypot(r-ARC_RADIUS, max(0., ARC_GAP-a)*ARC_RADIUS)

    n = 112
    bm = bmesh.new()
    rings = []
    for r, depth in profile:
        ring = []
        for j in range(n if r else 1):
            t = 2*pi*j/n
            d = distance(r, t)
            raised = RELIEF*.5*(1+cos(pi*min(1., d/.095))) if depth > .09 else 0.
            ring.append(bm.verts.new(point(r, t, depth+raised)))
        rings.append(ring)
    for i, (a, b) in enumerate(zip(rings, rings[1:])):
        for j in range(n):
            quad = [a[j%len(a)], a[(j+1)%len(a)], b[(j+1)%len(b)], b[j%len(b)]]
            face = bm.faces.new(list(dict.fromkeys(quad)))
            mid = (profile[i][0]+profile[i+1][0])*.5
            stripe = i >= 14 and distance(mid, (j+.5)*2*pi/n) < ARC_HALF_WIDTH
            face.material_index = 2 if stripe else int(i >= 8)
    f.add(bm, ("pad","indigo","piping"), (0,0,0))


def torso(f, width, depth):
    # Pole on the breast. A complete latitude loop defines the bib without raster steps.
    bm = bmesh.new()
    rings = []
    steps, sectors = 42, 72
    for i in range(steps+1):
        phi = pi*i/steps
        ring = []
        for k in range(sectors if 0 < i < steps else 1):
            t = 2*pi*k/sectors
            x, y, z = sin(phi)*cos(t), -cos(phi), sin(phi)*sin(t)
            y, z = y*cos(.238)-z*sin(.238), z*cos(.238)+y*sin(.238)
            taper = 1-.17*z
            ring.append(bm.verts.new((.64*width*x*taper, .566*depth*y*taper, .476+.465*z)))
        rings.append(ring)
    for i,(a,b) in enumerate(zip(rings, rings[1:])):
        for j in range(sectors):
            quad = [a[j%len(a)], a[(j+1)%len(a)], b[(j+1)%len(b)], b[j%len(b)]]
            face = bm.faces.new(list(dict.fromkeys(quad)))
            face.material_index = int(i < 11)
    f.add(bm, ("down", "custard"), (0,0,0))


def eye(f, side):
    # Optically continuous convex lens. The iris is inset toward the bill.
    bm = bmesh.new()
    bands = [(0,0,0,0),(.083,.095,-.016,.012),(.089,.115,-.016,-.006),
             (.094,.121,-.016,-.006),(.123,.135,0,-.004),(.128,.143,0,0)]
    # Subdivide the dome before laying down flush eye highlights.
    bands[1:1] = [tuple(v*i/6 for v in bands[1]) for i in range(1,6)]
    rings = []
    n = 48
    for i,(rx,rz,cx,cz) in enumerate(bands):
        ring = []
        for j in range(n if i else 1):
            a = 2*pi*j/n
            x,z = side*cx + rx*cos(a),cz+rz*sin(a)
            y = -.067+.057*((x/.128)**2+(z/.143)**2)
            ring.append(bm.verts.new((x,y,z)))
        rings.append(ring)
    for i,(a,b) in enumerate(zip(rings,rings[1:])):
        for j in range(n):
            face = bm.faces.new(list(dict.fromkeys([a[j%len(a)],a[(j+1)%len(a)],b[(j+1)%n],b[j]])))
            face.material_index = (0,1,2,3,2 if sin(2*pi*(j+.5)/n) > .08 else 3)[max(0,i-5)]
    pole = bm.verts.new((0,.083,0))
    for j in range(n):
        bm.faces.new([rings[-1][j-1],rings[-1][j],pole]).material_index = 3
    f.add(bm, ("espresso","chestnut","cocoa","cream"),(0,0,0))
    for dx,z,r in [(-.025,.052,.023),(.037,-.034,.009)]:
        x=dx-.016*side
        start = len(f.vertices)
        f.ball("ivory",(x,0,z),(r,.0026,r),n=20)
        inverse = f.transform.inverted()
        for v in f.vertices[start:]:
            q = inverse @ v
            q.y += -.067+.057*((q.x/.128)**2+(q.z/.143)**2)
            v.xyz = f.transform @ q


def face(f):
    for s in (-1, 1):
        # Keep the iris inside the lid on the curved forehead.
        f.transform = Matrix.Translation((s*.207,-.465,1.119)) @ Matrix.Rotation(s*.345,4,'Z')
        eye(f,s)
        f.transform = Matrix.Translation((s*.322,-.427,.938)) @ Matrix.Rotation(s*.574,4,'Z')
        f.ball("peach",(0,0,0),(.096,.025,.059),n=28)
        for i in (-1,1):
            f.ball("apricot",(.021*i,-.024,0),(.007,.004,.022),(0,.46,0),n=12)
    f.transform = Matrix.Identity(4)
    f.ball("bill",(0,-.541,.918),(.101,.077,.099),n=32)
    f.ball("mouth",(0,-.589,.923),(.087,.043,.076),n=32)
    f.ball("apricot",(0,-.617,.896),(.063,.019,.031))
    # A continuous soft arch across the upper bill, with a rolled smile at either end.
    k = len(f.vertices)
    f.ball("tangerine",(0,-.564,.983),(.140,.122,.048),n=44)
    for v in f.vertices[k:]:
        u = v.x/.140
        v.z += .013*cos(1.48*pi*u)-.013
    for s in (-1,1):
        f.ball("mouth",(s*.042,-.596,1.016),(.007,.009,.005),n=12)


def chick(cut="standard"):
    width, depth = CUTS[cut]
    f = Form()
    # A continuous pear-shaped body. Only the midsection changes between cuts.
    torso(f, width, depth)
    for i in (-1,0,1):
        f.ball("yolk" if i else "down",(.102*i,.518*depth,.399 if i else .433),
               (.106,.135,.207 if i else .251),(-.612,i*.648,0),taper=-.18)

    pivots = {"body":(0,0,.42), "head":(0,0,.815), "headset.R":(-.556,0,1.14)}
    for s,joint in [(-1,"wing.R"),(1,"wing.L")]:
        for toe in (-1,0,1):
            f.ball("bill",(.305*s+.080*toe,-.355,.097),
                   (.082,.151 if not toe else .128,.097),n=24)
        pivots[joint] = (s*.49,-.077,.697)
        f.joint = joint
        f.ball("yolk",(s*(.588-.55*(1-width)),-.204,.574),
               (.137,.204,.275),(-.44,-.59*s,0),n=32,taper=-.065)
        f.joint = "body"

    pivots["headset.L"] = (.556,0,1.14)
    f.joint = "head"
    f.ball("down",(0,-.015,1.033),(.572,.511,.482),n=64,taper=.09)
    face(f)
    # Single padded arch over the head. No second band across the nape.
    f.line("indigo",[(.568*cos(i*pi/48),-.056,1.044+.479*sin(i*pi/48))
                     for i in range(49)],.042,False,16)
    # The rolled forelock ends in a continuous rounded tip.
    bm = bmesh.new()
    rings = []
    for i in range(49):
        t = i / 48
        r, angle = .147-.085*t, -1.83+5.07*t
        pos = Vector((r*cos(angle), -.132-.041*t, 1.626+r*sin(angle)))
        axis = Vector((-.085*cos(angle)-5.07*r*sin(angle), -.041,
                       -.085*sin(angle)+5.07*r*cos(angle))).normalized()
        n = axis.cross(Vector((0,1,0))).normalized()
        b = axis.cross(n)
        radius = .044+.007*sin(t*pi)
        rings.append([bm.verts.new(pos+radius*(cos(j*pi/10)*n+sin(j*pi/10)*b))
                      for j in range(20)])
    for i in range(1,6):
        a = i*pi/12
        rings.append([bm.verts.new(pos+radius*(axis*sin(a)+cos(a)*(cos(j*pi/10)*n+sin(j*pi/10)*b)))
                      for j in range(20)])
    bm.faces.new(rings[0])
    tip = bm.verts.new(pos+radius*axis)
    for j in range(20):
        bm.faces.new((rings[-1][j-1],rings[-1][j],tip))
        for a,b in zip(rings,rings[1:]):
            bm.faces.new([a[j-1],a[j],b[j],b[j-1]])
    f.add(bm,"yolk",(0,0,0))
    for s,key in [(-1,"headset.R"),(1,"headset.L")]:
        f.joint=key
        shell(f,s)
    return f,pivots
