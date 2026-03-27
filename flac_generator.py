# flac_generator.py

from config import *

def extrude(v):
    x, z = v
    return (x, THICKNESS, z)


def format_point(p):
    return f"{p[0]} {p[1]} {p[2]}"


def generate_zone(vertices, layer):

    def format_point(p):
        return f"{p[0]} {p[1]} {p[2]}"

    if len(vertices) == 4:

        p0 = (vertices[0][0], 0.0, vertices[0][1])
        p1 = (vertices[1][0], 0.0, vertices[1][1])
        p2 = (vertices[0][0], 1.0, vertices[0][1])
        p3 = (vertices[3][0], 0.0, vertices[3][1])
        p6 = (vertices[2][0], 0.0, vertices[2][1])
        p7 = (vertices[2][0], 1.0, vertices[2][1])

        cmd = (
            "zone create brick ...\n"
            f"    point 0 {format_point(p0)} ...\n"
            f"    point 1 {format_point(p1)} ...\n"
            f"    point 2 {format_point(p2)} ...\n"
            f"    point 3 {format_point(p3)} ...\n"
            f"    point 6 {format_point(p6)} ...\n"
            f"    point 7 {format_point(p7)} ...\n"
            "    size 1 1 1 ...\n"
            "    ratio 1 1 1 ...\n"
            f"    group '{layer}'\n\n"
        )

        return cmd

    elif len(vertices) == 3:

        p0 = (vertices[0][0], 0.0, vertices[0][1])
        p1 = (vertices[1][0], 0.0, vertices[1][1])
        p2 = (vertices[0][0], 1.0, vertices[0][1])
        p3 = (vertices[2][0], 0.0, vertices[2][1])

        cmd = (
            "zone create wedge ...\n"
            f"    point 0 {format_point(p0)} ...\n"
            f"    point 1 {format_point(p1)} ...\n"
            f"    point 2 {format_point(p2)} ...\n"
            f"    point 3 {format_point(p3)} ...\n"
            "    size 1 1 1 ...\n"
            "    ratio 1 1 1 ...\n"
            f"    group '{layer}'\n\n"
        )

        return cmd