# dxf_reader.py

import ezdxf

def read_dxf(filepath):
    doc = ezdxf.readfile(filepath)
    msp = doc.modelspace()

    polygons = []

    for entity in msp:
        if entity.dxftype() != "LWPOLYLINE":
            continue

        vertices = [(p[0], p[1]) for p in entity.get_points()]
        closed = entity.closed
        layer = entity.dxf.layer

        handle = entity.dxf.handle

        polygons.append({
            "vertices": vertices,
            "closed": closed,
            "layer": layer,
            "handle": handle
        })

    return polygons