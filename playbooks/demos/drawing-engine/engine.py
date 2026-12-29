"""3D model in, styled 2D drawings (SVG + DXF) out. Every line is computed; no model guesses geometry.

Usage:
  python engine.py check  house.glb standard.json
  python engine.py draw   house.glb standard.json --out out [--scale 50]
Input: glTF/GLB (Y up, metres) or anything trimesh loads. Objects are styled by NAME.
"""
import argparse, json, math, os, re, sys
import numpy as np
import trimesh, ezdxf
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union, linemerge
from shapely.strtree import STRtree

EPS = 1e-5

def base_name(name):
    """'Glazing_2' and 'Glazing.001' are both 'Glazing'."""
    return re.sub(r"([._]\d+)+$", "", name)

def load(path):
    """-> list of (name, mesh) in world space, Z up."""
    scene = trimesh.load(path, force="scene")
    y_up = path.lower().endswith((".glb", ".gltf"))
    parts = []
    for node in scene.graph.nodes_geometry:
        transform, geom = scene.graph[node]
        mesh = scene.geometry[geom].copy()
        mesh.apply_transform(transform)
        if y_up:
            mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
        mesh.merge_vertices(merge_tex=True, merge_norm=True)
        parts.append((base_name(geom), mesh))
    return sorted(parts, key=lambda p: (p[0], tuple(p[1].bounds.ravel())))

def auto_views(parts, cut_height=1.2):
    lo = np.min([m.bounds[0] for _, m in parts], axis=0)
    hi = np.max([m.bounds[1] for _, m in parts], axis=0)
    c = (lo + hi) / 2
    far = 1.0
    def v(name, origin, look, up, cut):
        return dict(name=name, origin=origin, look=look, up=up, cut=cut)
    return [
        v("plan", [c[0], c[1], lo[2] + cut_height], [0, 0, -1], [0, 1, 0], True),
        v("section-AA", [c[0], c[1], c[2]], [0, 1, 0], [0, 0, 1], True),
        v("elevation-south", [c[0], lo[1] - far, c[2]], [0, 1, 0], [0, 0, 1], False),
        v("elevation-east", [hi[0] + far, c[1], c[2]], [-1, 0, 0], [0, 0, 1], False),
    ]

class Frame:
    """View coordinates: u right, v up, d distance beyond the view plane."""
    def __init__(self, view):
        self.o = np.array(view["origin"], float)
        self.f = np.array(view["look"], float); self.f /= np.linalg.norm(self.f)
        self.r = np.cross(self.f, np.array(view["up"], float)); self.r /= np.linalg.norm(self.r)
        self.t = np.cross(self.r, self.f)
    def __call__(self, pts):
        q = np.asarray(pts, float) - self.o
        return np.column_stack([q @ self.r, q @ self.t, q @ self.f])

def cut_polygons(mesh, frame):
    """Where the view plane passes through a solid: even-odd union of the section rings."""
    section = mesh.section(plane_origin=frame.o, plane_normal=frame.f)
    if section is None:
        return []
    area = Polygon()
    for loop in section.discrete:
        uv = frame(loop)[:, :2]
        if len(uv) >= 4:
            ring = Polygon(uv).buffer(0)
            if ring.area > EPS:
                area = area.symmetric_difference(ring)
    return [g for g in getattr(area, "geoms", [area]) if g.geom_type == "Polygon" and g.area > EPS]

def feature_edges(mesh, frame, angle=math.radians(20)):
    """Creases, open borders and silhouettes; flat-surface triangulation is dropped."""
    adj, edges = mesh.face_adjacency, mesh.face_adjacency_edges
    facing = mesh.face_normals @ frame.f
    keep = (mesh.face_adjacency_angles > angle) | ((facing[adj[:, 0]] > 1e-9) != (facing[adj[:, 1]] > 1e-9))
    border = trimesh.grouping.group_rows(mesh.edges_sorted, require_count=1)
    wanted = np.vstack([edges[keep], mesh.edges_sorted[border]]) if len(border) else edges[keep]
    return [frame(mesh.vertices[list(e)]) for e in wanted]

class Occluders:
    def __init__(self, triangles, cuts):
        self.polys, self.planes = [], []
        for t in triangles:                       # t: 3x3 array of (u, v, d)
            (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = t
            det = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
            if abs(det) < 1e-10:
                continue                          # edge-on triangle hides nothing
            self.polys.append(Polygon(t[:, :2])); self.planes.append(t)
        for poly in cuts:                         # cut material sits on the view plane, nearest of all
            self.polys.append(poly); self.planes.append(None)
        self.tree = STRtree(self.polys)

    def depth(self, i, x, y):
        t = self.planes[i]
        if t is None:
            return 0.0 if self.polys[i].buffer(1e-9).covers(Point(x, y)) else None
        (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = t
        det = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
        a = ((y2 - y3) * (x - x3) + (x3 - x2) * (y - y3)) / det
        b = ((y3 - y1) * (x - x3) + (x1 - x3) * (y - y3)) / det
        c = 1 - a - b
        if min(a, b, c) < -1e-9:
            return None
        return a * z1 + b * z2 + c * z3

    def hidden(self, x, y, d, candidates):
        for i in candidates:
            z = self.depth(i, x, y)
            if z is not None and z < d - 1e-4:
                return True
        return False

    def visible_parts(self, edge):
        """Split one projected edge wherever an occluder outline crosses it, keep the unhidden pieces."""
        a, b = edge[0], edge[1]
        line = LineString([a[:2], b[:2]])
        if line.length < EPS:
            return []
        cand = self.tree.query(line, predicate="intersects")
        axis = b[:2] - a[:2]; L2 = float(axis @ axis)
        cuts = {0.0, 1.0}
        for i in cand:
            hit = line.intersection(self.polys[i].boundary)
            for g in getattr(hit, "geoms", [hit]):
                for xy in getattr(g, "coords", []):
                    s = float((np.array(xy) - a[:2]) @ axis / L2)
                    if 0 < s < 1:
                        cuts.add(round(s, 9))
        n = np.array([-axis[1], axis[0]]) / math.sqrt(L2) * 2e-5
        out, cuts = [], sorted(cuts)
        for s0, s1 in zip(cuts, cuts[1:]):
            if (s1 - s0) * math.sqrt(L2) < EPS:
                continue
            p = a + (b - a) * (s0 + s1) / 2
            # hidden only when the surface covers BOTH sides of the line (so outlines stay visible)
            if all(self.hidden(p[0] + k * n[0], p[1] + k * n[1], p[2], cand) for k in (1, -1)):
                continue
            out.append(LineString([(a + (b - a) * s0)[:2], (a + (b - a) * s1)[:2]]))
        return out

def style_for(standard, name):
    return {**standard.get("default", {}), **standard.get("objects", {}).get(name, {})}

def draw_view(parts, view, standard):
    frame = Frame(view)
    cuts, triangles, edges = [], [], []
    for name, mesh in parts:
        if view["cut"]:
            cuts += [(name, p) for p in cut_polygons(mesh, frame)]
            mesh = mesh.slice_plane(frame.o, frame.f)        # keep only what is beyond the plane
            if mesh is None or len(mesh.faces) == 0:
                continue
            mesh.merge_vertices()
        triangles += list(frame(mesh.vertices)[mesh.faces])
        edges += [(name, e) for e in feature_edges(mesh, frame)]
    occ = Occluders(triangles, [p for _, p in cuts])
    seen = {}
    for name, e in edges:
        seen.setdefault(name, []).extend(occ.visible_parts(e))
    outline = unary_union([p.boundary for _, p in cuts]).buffer(1e-4) if cuts else None
    lines, taken = {}, None
    for name in sorted(seen):
        merged = unary_union(seen[name]) if seen[name] else LineString()
        if outline is not None:
            merged = merged.difference(outline)              # the cut outline is drawn once, heavy
        if taken is not None:
            merged = merged.difference(taken)                # no doubled lines between neighbours
        if merged.is_empty:
            continue
        buf = merged.buffer(1e-4)
        taken = buf if taken is None else taken.union(buf)
        if merged.geom_type == "MultiLineString":
            merged = linemerge(merged)
        lines[name] = [g for g in getattr(merged, "geoms", [merged]) if g.geom_type == "LineString" and g.length > 5e-4]
    return dict(cuts=cuts, lines=lines)

def hatch_lines(poly, angle, spacing):
    """Parallel lines at a world-anchored spacing, clipped to the polygon."""
    a = math.radians(angle)
    along, across = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    x0, y0, x1, y1 = poly.bounds
    corners = np.array([[x0, y0], [x0, y1], [x1, y0], [x1, y1]])
    s, t = corners @ along, corners @ across
    out = []
    for k in range(math.floor(t.min() / spacing), math.ceil(t.max() / spacing) + 1):
        ln = LineString([along * s.min() + across * k * spacing, along * s.max() + across * k * spacing])
        hit = poly.intersection(ln)
        out += [g for g in getattr(hit, "geoms", [hit]) if g.geom_type == "LineString" and g.length > EPS]
    return out

def write_svg(path, drawing, standard, scale):
    geoms = [p for _, p in drawing["cuts"]] + [l for ls in drawing["lines"].values() for l in ls]
    if not geoms:
        raise SystemExit(f"{path}: nothing to draw in this view")
    x0, y0, x1, y1 = unary_union([box(*g.bounds) for g in geoms]).bounds
    k = 1000.0 / scale                                     # model metres -> paper millimetres
    m = 10.0
    W, H = (x1 - x0) * k + 2 * m, (y1 - y0) * k + 2 * m
    X = lambda x: f"{(x - x0) * k + m:.3f}"
    Y = lambda y: f"{(y1 - y) * k + m:.3f}"
    def d(coords, close=False):
        return "M" + " L".join(f"{X(x)} {Y(y)}" for x, y in coords) + (" Z" if close else "")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.2f}mm" height="{H:.2f}mm" viewBox="0 0 {W:.2f} {H:.2f}">',
           f'<rect width="{W:.2f}" height="{H:.2f}" fill="#fff"/>']
    for name, ls in drawing["lines"].items():
        st = style_for(standard, name)
        out.append(f'<path data-object="{name}" fill="none" stroke="{st.get("colour", "#000")}" stroke-width="{st.get("line_weight", 0.18)}" stroke-linecap="round" d="{" ".join(d(l.coords) for l in ls)}"/>')
    for name, poly in drawing["cuts"]:
        st = style_for(standard, name)
        rings = " ".join(d(r.coords, True) for r in [poly.exterior, *poly.interiors])
        out.append(f'<path data-cut="{name}" fill="{st.get("fill", "#fff")}" fill-rule="evenodd" stroke="none" d="{rings}"/>')
        h = st.get("hatch")
        if h:
            segs = " ".join(d(l.coords) for l in hatch_lines(poly, h["angle"], h["spacing"]))
            out.append(f'<path fill="none" stroke="{st.get("colour", "#000")}" stroke-width="{h.get("weight", 0.09)}" d="{segs}"/>')
        out.append(f'<path fill="none" stroke="{st.get("colour", "#000")}" stroke-width="{st.get("cut_weight", 0.5)}" stroke-linejoin="round" d="{rings}"/>')
    out.append("</svg>")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))

def write_dxf(path, drawing, standard):
    doc = ezdxf.new("R2010", setup=True)
    doc.units = ezdxf.units.M
    msp = doc.modelspace()
    def layer(name, weight_mm):
        if name not in doc.layers:
            weights = [13, 18, 25, 35, 50, 70, 100]       # DXF lineweights, 1/100 mm
            doc.layers.add(name, lineweight=min(weights, key=lambda w: abs(w - weight_mm * 100)))
        return name
    for name, ls in drawing["lines"].items():
        st = style_for(standard, name)
        ly = layer(st.get("layer", "0-OTHER") + "-SEEN", st.get("line_weight", 0.18))
        for l in ls:
            msp.add_lwpolyline(list(l.coords), dxfattribs={"layer": ly})
    for name, poly in drawing["cuts"]:
        st = style_for(standard, name)
        ly = layer(st.get("layer", "0-OTHER") + "-CUT", st.get("cut_weight", 0.5))
        rings = [list(r.coords) for r in [poly.exterior, *poly.interiors]]
        for r in rings:
            msp.add_lwpolyline(r, close=True, dxfattribs={"layer": ly})
        h = st.get("hatch")
        if h:                                              # a real DXF HATCH entity, not exploded lines
            entity = msp.add_hatch(dxfattribs={"layer": layer(st.get("layer", "0-OTHER") + "-HATCH", 0.13)})
            a, sp = math.radians(h["angle"]), h["spacing"]
            entity.set_pattern_fill("USER", definition=[[h["angle"], (0, 0), (-math.sin(a) * sp, math.cos(a) * sp), []]])
            for r in rings:
                entity.paths.add_polyline_path(r, is_closed=True)
    doc.saveas(path)

def check(parts, standard):
    """Refuse to draw quietly from a bad model."""
    problems = []
    for name, mesh in parts:
        if name not in standard.get("objects", {}):
            problems.append(f"no style for object '{name}' (default will be used)")
        if not mesh.is_watertight:
            problems.append(f"'{name}' is not a closed solid: its cut may be missing or wrong")
    return sorted(set(problems))

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["check", "draw"])
    ap.add_argument("model"); ap.add_argument("standard")
    ap.add_argument("--out", default="out"); ap.add_argument("--scale", type=float, default=50)
    ap.add_argument("--cut-height", type=float, default=1.2)
    args = ap.parse_args(argv)
    with open(args.standard, encoding="utf-8") as fh:
        standard = json.load(fh)
    parts = load(args.model)
    problems = check(parts, standard)
    for p in problems:
        print("check:", p)
    if args.command == "check":
        print(f"{len(parts)} objects, {len(problems)} problems")
        return 1 if problems else 0
    os.makedirs(args.out, exist_ok=True)
    for view in standard.get("views") or auto_views(parts, args.cut_height):
        drawing = draw_view(parts, view, standard)
        write_svg(f"{args.out}/{view['name']}.svg", drawing, standard, args.scale)
        write_dxf(f"{args.out}/{view['name']}.dxf", drawing, standard)
        print(f"{view['name']}: {len(drawing['cuts'])} cut faces, {sum(map(len, drawing['lines'].values()))} seen lines")
    return 0

if __name__ == "__main__":
    sys.exit(main())
