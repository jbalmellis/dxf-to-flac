# main.py

from dxf_reader import read_dxf
from validator_individual import validate_polygon
from validator_global import validate_global
from geometry_utils import order_vertices_ccw
from flac_generator import generate_zone

def main():
    polygons = read_dxf("input.dxf")
    errors = []

    # Validación individual
    for i, poly in enumerate(polygons):
        errors += validate_polygon(poly, i)

    # Validación global
    errors += validate_global(polygons)

    if errors:
        with open("errores.txt", "w") as f:
            for e in errors:
                f.write(e + "\n")
        return

    # Ordenar vértices
    for poly in polygons:
        poly["vertices"] = order_vertices_ccw(poly["vertices"])

    layers = sorted(set(p["layer"] for p in polygons))

    # Construir contenido completo en memoria
    output_text = ""

    for layer in layers:
        for poly in polygons:
            if poly["layer"] == layer:
                output_text += generate_zone(poly["vertices"], layer)

    output_text += "\nzone aspect-ratio\n"

    # Escribir .f3dat
    with open("mesh_generado.f3dat", "w") as f:
        f.write(output_text)

    # Escribir .txt
    with open("mesh_generado.txt", "w") as f:
        f.write(output_text)


if __name__ == "__main__":
    main()