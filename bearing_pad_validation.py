"""Additional checks for separate POM/metal solids and uninstalled pad geometry."""
import numpy as np
import trimesh


def validate_models(**kwargs):
    part = kwargs["part"]
    recipe = part["three_d_model_details"]
    scene = kwargs["scene"]
    expected = recipe["parameters"]["components"]
    if set(scene.geometry) != {component["name"] for component in expected}:
        raise ValueError("Missing named wheel, race, closure or spacer component")
    for component in expected:
        mesh = scene.geometry[component["name"]]
        if not mesh.is_watertight or not mesh.is_winding_consistent or mesh.volume <= 0:
            raise ValueError("Invalid individual wheel component")
        material = recipe[recipe["material_mapping"][component["material_key"]]]
        colour = [round(value * 255) for value in material["base_colour_srgb"]] + [255]
        if not np.array_equal(mesh.visual.material.baseColorFactor, colour):
            raise ValueError("GLB wheel material differs from populated colour")
        if not np.isclose(mesh.visual.material.metallicFactor, material["metallic"]):
            raise ValueError("GLB material metalness differs from populated recipe")
    pad_scene = trimesh.load(kwargs["output"] / f"pad_{kwargs['variant']}.glb", force="scene")
    if set(pad_scene.geometry) != {"wheel_body"}:
        raise ValueError("Bare-pad export contains bearing parts")
    pad = pad_scene.geometry["wheel_body"]
    p = part["pad_dimensions_mm"]
    if not pad.is_watertight or pad.volume <= 0 or not np.allclose(pad.extents, np.array([p["outside_mm"], p["width_mm"], p["outside_mm"]]) * 0.001, atol=3e-8):
        raise ValueError("Bare-pad envelope differs from declared body")
    face = pad.vertices[np.isclose(pad.vertices[:, 1], pad.bounds[1, 1], atol=1e-8)]
    if not np.isclose(np.linalg.norm(face[:, [0, 2]], axis=1).min(), p["seat_mm"] * 0.0005, atol=3e-8):
        raise ValueError("Uninstalled pad seat differs from declaration")
