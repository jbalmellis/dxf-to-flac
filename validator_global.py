# validator_global.py

from config import *
import math

def normalize_edge(v1, v2):
    return tuple(sorted([v1, v2]))


def validate_global(polygons):
    errors = []
    edge_count = {}
    nodes = []

    for poly in polygons:
        verts = poly["vertices"]
        n = len(verts)

        for i in range(n):
            v1 = verts[i]
            v2 = verts[(i + 1) % n]

            edge = normalize_edge(v1, v2)
            edge_count[edge] = edge_count.get(edge, 0) + 1

        nodes.extend(verts)

    for edge, count in edge_count.items():
        if count > 2:
            errors.append(f"Arista compartida más de dos veces: {edge}")

    # nodos casi coincidentes
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            dx = nodes[i][0] - nodes[j][0]
            dy = nodes[i][1] - nodes[j][1]
            dist = math.hypot(dx, dy)

            if TOL_GEOM < dist < REPORT_THRESHOLD:
                errors.append(f"Nodos casi coincidentes: {nodes[i]} y {nodes[j]}")

    return errors