# validator_individual.py

from config import *
from geometry_utils import *

def validate_polygon(poly, index):
    errors = []

    vertices = poly["vertices"]
    layer = poly["layer"]
    handle = poly.get("handle", "N/A")

    # 1. Verificar que esté cerrada
    if not poly["closed"]:
        errors.append(
            f"[Elemento {index} | Handle {handle} | Layer {layer}] "
            f"Polilínea no cerrada. Vertices: {vertices}"
        )

    # 2. Verificar número de vértices
    if len(vertices) not in (3, 4):
        errors.append(
            f"[Elemento {index} | Handle {handle} | Layer {layer}] "
            f"Número inválido de vértices ({len(vertices)}). Vertices: {vertices}"
        )

    # 3. Redondear coordenadas
    vertices = [round_vertex(v, ROUND_DECIMALS) for v in vertices]

    # 4. Verificar vértices duplicados
    if len(set(vertices)) != len(vertices):
        errors.append(
            f"[Elemento {index} | Handle {handle} | Layer {layer}] "
            f"Vértices duplicados. Vertices: {vertices}"
        )

    # 5. Verificar área mínima
    area = abs(polygon_area(vertices))
    if area <= TOL_GEOM:
        errors.append(
            f"[Elemento {index} | Handle {handle} | Layer {layer}] "
            f"Área demasiado pequeña ({area}). Vertices: {vertices}"
        )

    # 6. Verificar convexidad
    if not is_convex(vertices):
        errors.append(
            f"[Elemento {index} | Handle {handle} | Layer {layer}] "
            f"Polígono no convexo. Vertices: {vertices}"
        )

    # Guardamos los vértices redondeados de vuelta
    poly["vertices"] = vertices

    return errors