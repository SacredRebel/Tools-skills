"""Builds the test model: a small house whose objects are named by material, as the style file expects."""
import math, sys
import numpy as np, trimesh

def block(x0, y0, z0, x1, y1, z1):
    return trimesh.creation.box(bounds=[[x0, y0, z0], [x1, y1, z1]])

def parts():
    shell = trimesh.boolean.difference([block(0, 0, 0, 6, 4, 2.7), block(.3, .3, -1, 5.7, 3.7, 4)])
    openings = [block(.8, -.5, .9, 2.0, .5, 2.1), block(4.0, -.5, .9, 5.2, .5, 2.1),   # south windows
                block(2.5, -.5, 0, 3.5, .5, 2.1),                                      # door
                block(5.5, 1.2, .9, 6.5, 2.8, 2.1)]                                    # east window
    wall = trimesh.boolean.difference([shell, *openings])
    roof = trimesh.creation.extrude_polygon(
        __import__("shapely").geometry.Polygon([(-.3, 2.7), (6.3, 2.7), (3, 4.2)]), height=4.6)
    # extrude_polygon draws in XY and extrudes +Z: stand it up so the gable faces south
    roof.apply_transform(np.array([[1, 0, 0, 0], [0, 0, -1, 4.3], [0, 1, 0, 0], [0, 0, 0, 1.]]))
    table = trimesh.boolean.union([block(2.2, 1.6, .72, 3.8, 2.6, .76)] +
                                  [block(x, y, 0, x + .08, y + .08, .73) for x in (2.25, 3.67) for y in (1.65, 2.47)])
    return {
        "Concrete slab": block(-.1, -.1, -.25, 6.1, 4.1, 0),
        "Brick wall": wall,
        "Roof": roof,
        "Glazing_1": block(.8, .12, .9, 2.0, .16, 2.1),
        "Glazing_2": block(4.0, .12, .9, 5.2, .16, 2.1),
        "Glazing_3": block(5.84, 1.2, .9, 5.88, 2.8, 2.1),
        "Table": table,
    }

def write(path="house.glb"):
    scene = trimesh.Scene()
    y_up = trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0])
    for name, mesh in parts().items():
        m = mesh.copy(); m.apply_transform(y_up)
        scene.add_geometry(m, geom_name=name, node_name=name)
    scene.export(path)
    return path

if __name__ == "__main__":
    print(write(sys.argv[1] if len(sys.argv) > 1 else "house.glb"))
