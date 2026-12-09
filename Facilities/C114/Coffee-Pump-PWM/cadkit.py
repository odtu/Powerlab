"""Shared helpers: mesh export, Bambu Studio 3MF writer, preview renderer."""
import json
import math
import zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

import numpy as np
from manifold3d import CrossSection, Manifold

SEG = 64


# ---- geometry helpers ------------------------------------------------------
def xz_extrude(cs, t, y0=None):
    """2D section drawn in (x, z) -> solid along y. Centred on y=0 unless y0 (front face) given."""
    m = Manifold.extrude(cs, t).rotate((90, 0, 0))          # occupies y in [-t, 0]
    return m.translate((0, t if y0 is None else y0 + t, 0)).translate((0, -t / 2 if y0 is None else 0, 0))


def teardrop(cx, cz, d):
    """Hole section for a horizontal hole printed upright: circle + 45 deg point up."""
    r = d / 2
    return CrossSection.batch_hull([
        CrossSection.circle(r, SEG).translate((cx, cz)),
        CrossSection.square((0.01, 0.01), center=True).translate((cx, cz + r * math.sqrt(2))),
    ])


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def snap_up(z, layer):
    return math.ceil(round(z / layer, 6)) * layer


# ---- export ----------------------------------------------------------------
def to_arrays(m):
    mesh = m.to_mesh()
    return np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts)


def write_stl(path, m):
    import trimesh
    trimesh.Trimesh(*to_arrays(m), process=False).export(path)


def write_3mf(path, part, mods, pauses=(), project_settings=None, layer=None, title="part"):
    """Bambu Studio / Orca project.

    part   : Manifold, the printed body (normal part)
    mods   : {name: (Manifold, {bambu_setting: value})} -> modifier parts
    pauses : layer top Z values; the printer pauses (M400 U1) before that layer
    """
    def mesh_xml(oid, m):
        v, f = to_arrays(m)
        vs = "".join(f'<vertex x="{a:.5f}" y="{b:.5f}" z="{c:.5f}"/>' for a, b, c in v)
        ts = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in f)
        return f'<object id="{oid}" type="model"><mesh><vertices>{vs}</vertices><triangles>{ts}</triangles></mesh></object>\n'

    parts = [(title, "normal_part", part, {})] + [
        (f"zone_{k}", "modifier_part", m, s) for k, (m, s) in mods.items()]
    NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
          'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
          'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
    sub = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
           ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
           + "".join(mesh_xml(i + 1, p[2]) for i, p in enumerate(parts))
           + ' </resources>\n <build/>\n</model>\n')
    obj = len(parts) + 1
    comps = "".join(f'<component p:path="/3D/Objects/object_1.model" objectid="{i + 1}" '
                    f'transform="1 0 0 0 1 0 0 0 1 0 0 0"/>' for i in range(len(parts)))
    main = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
            ' <metadata name="Application">BambuStudio-02.04.00.70</metadata>\n'
            ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
            f' <metadata name="Title">{title}</metadata>\n'
            f' <resources>\n  <object id="{obj}" type="model"><components>{comps}</components></object>\n </resources>\n'
            f' <build>\n  <item objectid="{obj}" transform="1 0 0 0 1 0 0 0 1 128 128 0" printable="1"/>\n </build>\n</model>\n')

    def meta(k, val):
        return f'<metadata key={quoteattr(k)} value={quoteattr(str(val))}/>'
    cfg_parts = "".join(
        f'  <part id="{i + 1}" subtype="{sub_t}">{meta("name", name)}'
        f'{meta("matrix", "1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1")}'
        + "".join(meta(k, val) for k, val in settings.items()) + '</part>\n'
        for i, (name, sub_t, _, settings) in enumerate(parts))
    cfg = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'
           f' <object id="{obj}">{meta("name", title)}{meta("extruder", 1)}\n{cfg_parts} </object>\n'
           f' <plate>{meta("plater_id", 1)}{meta("plater_name", "")}{meta("locked", "false")}'
           f'<model_instance>{meta("object_id", obj)}{meta("instance_id", 0)}{meta("identify_id", 1)}</model_instance></plate>\n'
           f' <assemble><assemble_item object_id="{obj}" instance_id="0" transform="1 0 0 0 1 0 0 0 1 128 128 0" offset="0 0 0"/></assemble>\n'
           '</config>\n')
    pause_xml = ""
    if pauses:
        rows = "".join(f'<layer top_z="{z:.2f}" type="1" extruder="1" color="" extra="" gcode="M400 U1"/>\n'
                       for z in sorted(pauses))
        pause_xml = ('<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n<plate>\n<plate_info id="1"/>\n'
                     + rows + '<mode value="SingleExtruder"/>\n</plate>\n</custom_gcodes_per_layer>\n')

    ct = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
          ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
          ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
          ' <Default Extension="png" ContentType="image/png"/>\n</Types>\n')
    rel = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
           ' <Relationship Target="{t}" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
           '</Relationships>\n')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rel.replace("{t}", "/3D/3dmodel.model"))
        z.writestr("3D/_rels/3dmodel.model.rels", rel.replace("{t}", "/3D/Objects/object_1.model"))
        z.writestr("3D/3dmodel.model", main)
        z.writestr("3D/Objects/object_1.model", sub)
        z.writestr("Metadata/model_settings.config", cfg)
        if pause_xml:
            z.writestr("Metadata/custom_gcode_per_layer.xml", pause_xml)
        if project_settings and Path(project_settings).exists():
            ps = json.loads(Path(project_settings).read_text(encoding="utf-8"))
            if layer:
                ps["layer_height"] = f"{layer:g}"
            z.writestr("Metadata/project_settings.config", json.dumps(ps, indent=4))


# ---- preview ---------------------------------------------------------------
def render(path, panels, suptitle="", cols=2, size=(6, 3.8)):
    """panels: list of (meshes, elev, azim, title); meshes = [(Manifold, rgb), ...].
    Orthographic, painter's algorithm on a subdivided mesh, back-face culled."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    import trimesh.remesh

    cache = {}

    def prep(m):
        if id(m) not in cache:
            v, f = to_arrays(m)
            v, f = trimesh.remesh.subdivide_to_size(v, f, max_edge=1.5)
            t = v[f]
            n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
            cache[id(m)] = (t, n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12))
        return cache[id(m)]

    rows = math.ceil(len(panels) / cols)
    fig, axs = plt.subplots(rows, cols, figsize=(size[0] * cols, size[1] * rows), dpi=130, squeeze=False)
    for ax in axs.flat:
        ax.axis("off")
    for ax, (meshes, elev, azim, title) in zip(axs.flat, panels):
        e, a = np.radians(elev), np.radians(azim)
        d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])  # towards camera
        right = np.cross([0, 0, 1], d); right /= np.linalg.norm(right)
        up = np.cross(d, right)
        light = 0.6 * d + np.array([-0.3, -0.2, 0.7]); light /= np.linalg.norm(light)
        T, C = [], []
        for m, rgb in meshes:
            t, n = prep(m)
            keep = n @ d > 1e-6
            t, n = t[keep], n[keep]
            shade = 0.30 + 0.70 * np.clip(n @ light, 0, 1)
            T.append(t); C.append(np.clip(np.asarray(rgb)[None] * shade[:, None] + 0.12, 0, 1))
        t, c = np.concatenate(T), np.concatenate(C)
        order = np.argsort(t.mean(1) @ d)
        t, c = t[order], c[order]
        ax.add_collection(PolyCollection(np.stack([t @ right, t @ up], -1), facecolors=c, edgecolors=c, linewidths=0.3))
        ax.autoscale(); ax.set_aspect("equal"); ax.set_title(title)
    fig.suptitle(suptitle)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
