# geometry_utils.py

import math

def round_vertex(v, decimals):
    return (round(v[0], decimals), round(v[1], decimals))


def polygon_area(vertices):
    area = 0.0
    n = len(vertices)
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]
        area += x1 * y2 - x2 * y1
    return area / 2.0


def is_convex(vertices):
    n = len(vertices)
    if n < 3:
        return False

    sign = None
    for i in range(n):
        dx1 = vertices[(i + 1) % n][0] - vertices[i][0]
        dy1 = vertices[(i + 1) % n][1] - vertices[i][1]
        dx2 = vertices[(i + 2) % n][0] - vertices[(i + 1) % n][0]
        dy2 = vertices[(i + 2) % n][1] - vertices[(i + 1) % n][1]

        cross = dx1 * dy2 - dy1 * dx2

        if cross != 0:
            current_sign = cross > 0
            if sign is None:
                sign = current_sign
            elif sign != current_sign:
                return False

    return True


def centroid(vertices):
    x = sum(v[0] for v in vertices) / len(vertices)
    y = sum(v[1] for v in vertices) / len(vertices)
    return (x, y)


def order_vertices_ccw(vertices):
    cx, cy = centroid(vertices)

    vertices = sorted(
        vertices,
        key=lambda v: math.atan2(v[1] - cy, v[0] - cx)
    )

    if polygon_area(vertices) < 0:
        vertices.reverse()

    # vértice base: menor Y (vertical CAD), luego menor X
    base = min(vertices, key=lambda v: (v[1], v[0]))
    idx = vertices.index(base)

    return vertices[idx:] + vertices[:idx]