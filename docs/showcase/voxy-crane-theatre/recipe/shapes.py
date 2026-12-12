"""Small solid-colour mesh vocabulary. All dimensions are in metres."""
from math import sin, cos, tau
from functools import lru_cache

import bpy
import bmesh
from mathutils import Euler, Matrix, Vector

PALETTE = dict(
    ink="102544", signal="16B9E6", cobalt="215AC4", paper="FFFAF0", milk="FFF6E5",
    ivory="FFFEF8", plum="392735", tab="62C6D2", tabBack="465785", amber="E9AD55",
    gold="FFCB46", blush="F19D90", coral="E56550", butter="FFD258", bill="F5853E",
    velvet="A62E53", shade="551D48", rose="DC5264", lagoon="216080", sea="3D93AD",
    midnight="152049", sky="293C73", honey="E59434", glow="FFE2A0", mint="89F6E0",
)


@lru_cache(None)
def paint(key):
    mat = bpy.data.materials.new(key)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    def linear(i):
        c = int(PALETTE[key][i:i+2], 16) / 255
        return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    color = tuple(map(linear, (0, 2, 4))) + (1,)
    mat.diffuse_color = shader.inputs["Base Color"].default_value = color
    shader.inputs["Roughness"].default_value = .24 if key in ("plum", "amber", "espresso", "chestnut") else .46
    if key in ("honey", "amber"):
        shader.inputs["Metallic"].default_value = .46
    if key in ("glow", "mint"):
        shader.inputs["Emission Color"].default_value = color
        shader.inputs["Emission Strength"].default_value = 1.65
    return mat


class Form:
    """Assemble disconnected solid pieces with one material and one joint per piece."""
    def __init__(self):
        self.vertices, self.faces, self.surfaces, self.weights = [], [], [], {}
        self.joint = "body"
        self.transform = Matrix.Identity(4)

    def add(self, bm, key, pos, rot=(0, 0, 0), bevel=0, smooth=True):
        if bevel:
            bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
            bm.normal_update()
            bmesh.ops.bevel(bm, geom=[*bm.verts, *bm.edges], offset=bevel, segments=5, affect='EDGES')
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        bm.verts.index_update()
        start = len(self.vertices)
        transform = self.transform @ Matrix.Translation(pos) @ Euler(rot).to_matrix().to_4x4()
        self.vertices.extend(transform @ v.co for v in bm.verts)
        self.weights.setdefault(self.joint, []).extend(range(start, len(self.vertices)))
        for f in bm.faces:
            self.faces.append([start + v.index for v in f.verts])
            material = key[f.material_index] if isinstance(key, tuple) else key
            self.surfaces.append((material, smooth))
        bm.free()

    def ball(self, key, pos, size, rot=(0, 0, 0), n=24, taper=0):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n//2, radius=1)
        for v in bm.verts:
            factor = 1 - taper * v.co.z
            v.co.x *= size[0] * factor
            v.co.y *= size[1] * factor
            v.co.z *= size[2]
        self.add(bm, key, pos, rot)

    def box(self, key, pos, size, bevel=.02, rot=(0, 0, 0)):
        bm = bmesh.new()
        if not bevel:
            bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Diagonal((*size, 1)))
        else:
            # Sample a rounded cuboid as the offset surface of its inset box.
            # Welding by grid index gives continuous normals at the corner patches.
            steps = 5 if bevel > .06 else 2
            last = steps*2 + 1
            inset = Vector([d/2-bevel for d in size])
            vertices = {}

            def vertex(index):
                if index not in vertices:
                    signs = Vector([1 if i > steps else -1 for i in index])
                    offset = Vector([s*(steps-min(i, last-i)) for i, s in zip(index, signs)])
                    vertices[index] = bm.verts.new(inset*signs + offset.normalized()*bevel)
                return vertices[index]

            for axis in range(3):
                for side in (0, last):
                    for i in range(last):
                        for j in range(last):
                            corners = [(side, i, j), (side, i+1, j),
                                       (side, i+1, j+1), (side, i, j+1)]
                            bm.faces.new([vertex(c[axis:]+c[:axis]) for c in corners])
        self.add(bm, key, pos, rot, 0, bool(bevel))

    def disc(self, key, pos, radius, depth, bevel=.012, rot=(0, 0, 0), n=48, top=None):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=radius,
                              radius2=radius if top is None else top, depth=depth)
        self.add(bm, key, pos, rot, bevel)

    def cutout(self, key, pos, points, depth, bevel=.01, rot=(0, 0, 0)):
        bm = bmesh.new()
        rings = [[bm.verts.new((x, y, z)) for x, z in points] for y in (-depth/2, depth/2)]
        for ring in rings:
            bm.faces.new(ring)
        a, b = rings
        for i in range(len(a)):
            bm.faces.new((a[i-1], a[i], b[i], b[i-1]))
        self.add(bm, key, pos, rot, bevel, bool(bevel))

    def facet(self, key, a, b, c, thickness=.012):
        """A folded paper panel with finite thickness and flat, closed edges."""
        a, b, c = map(Vector, (a, b, c))
        offset = (b-a).cross(c-a).normalized() * (thickness/2)
        bm = bmesh.new()
        front = [bm.verts.new(p+offset) for p in (a, b, c)]
        back = [bm.verts.new(p-offset) for p in (a, b, c)]
        bm.faces.new(front)
        bm.faces.new(back)
        for i in range(3):
            bm.faces.new((front[i-1], front[i], back[i], back[i-1]))
        self.add(bm, key, (0, 0, 0), smooth=False)

    def line(self, key, path, radius, caps=True, sides=10):
        pts = list(map(Vector, path))
        bm = bmesh.new()
        normal = (pts[1]-pts[0]).orthogonal().normalized()
        rings = []
        for i, p in enumerate(pts):
            axis = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized()
            cross = axis.cross(normal).normalized()
            normal = cross.cross(axis)
            rings.append([bm.verts.new(p + radius*(cos(t)*normal+sin(t)*cross))
                          for t in (tau*j/sides for j in range(sides))])
        for a, b in zip(rings, rings[1:]):
            for i in range(sides):
                bm.faces.new((a[i-1], a[i], b[i], b[i-1]))
        bm.faces.new(rings[0])
        bm.faces.new(rings[-1])
        self.add(bm, key, (0, 0, 0))
        if caps:
            for p in (pts[0], pts[-1]):
                self.ball(key, p, (radius,)*3, n=12)

    def bake(self, name, skin=False):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.vertices, [], self.faces)
        assert not mesh.validate(), name
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
        slots = {}
        for poly, (key, smooth) in zip(mesh.polygons, self.surfaces):
            if key not in slots:
                slots[key] = len(slots)
                mesh.materials.append(paint(key))
            poly.material_index = slots[key]
            poly.use_smooth = smooth
        if skin:
            for bone, ids in self.weights.items():
                obj.vertex_groups.new(name=bone).add(ids, 1, 'REPLACE')
        # Preserve the large planar faces of bevelled boxes under grazing light.
        mod = obj.modifiers.new("Studio normals", 'WEIGHTED_NORMAL')
        mod.keep_sharp = True
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
        return obj
