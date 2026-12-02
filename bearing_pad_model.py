"""Material-aware wheel assets from populated polygons; no STL intermediates."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile

import numpy as np
import trimesh

from bearing_io import ROOT, records, write_json, write_text
from bearing_model_geometry import build_model
from working_three_d_model import cached, fingerprint as bearing_fingerprint


def export_scene(**kwargs):
    recipe = kwargs["recipe"]
    scene = trimesh.Scene()
    components = kwargs.get("components", recipe["parameters"]["components"])
    for component in components:
        single = copy.deepcopy(recipe)
        single["parameters"]["components"] = [component]
        mesh = build_model(recipe=single, variant=kwargs["variant"])
        mesh.apply_transform(np.array(recipe["glb_transform"]))
        material = recipe[recipe["material_mapping"][component["material_key"]]]
        mesh.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
            name=material["name"],
            baseColorFactor=[round(value * 255) for value in material["base_colour_srgb"]] + [255],
            metallicFactor=material["metallic"],
            roughnessFactor=material["roughness"],
        ))
        scene.add_geometry(mesh, node_name=component["name"], geom_name=component["name"])
    scene.metadata.update(units="metres", source_units="mm", up_axis="Y")
    Path(kwargs["path"]).write_bytes(trimesh.exchange.gltf.export_glb(scene))


def write_scad(**kwargs):
    part = kwargs["part"]
    settings = part["oobb_details"]
    for name, components in [("3dpr.scad", settings["components"]), ("pad_only.scad", settings["bare_pad_components"])]:
        lines = ["// V-slot bearing pad; dimensions in millimetres.", "// " + part["model_note"], f"$fn = {settings['angular_segments']};", ""]
        for component in components:
            colour = settings["materials"][component["material_key"]]["base_colour_srgb"]
            lines.append("// " + component["name"])
            lines.append("color(" + json.dumps(colour) + ") rotate_extrude() polygon(points=" + json.dumps(component["profile_mm"]) + ");")
        write_text(path=Path(kwargs["folder"]) / name, text="\n".join(lines) + "\n")


def fingerprint(**kwargs):
    digest = hashlib.sha256(bearing_fingerprint(**kwargs).encode())
    digest.update(Path(__file__).read_bytes())
    return digest.hexdigest()


def generate_assets(**kwargs):
    from mechanical_model_render import render_studio
    from mechanical_model_views import export_views

    part = kwargs["part"]
    recipe = part["three_d_model_details"]
    if recipe["model_formats"] != ["glb"]:
        raise ValueError("Wheel exports must be GLB only")
    folder = Path(kwargs["folder"])
    output = folder / "three_d_model"
    current = fingerprint(recipe=recipe)
    write_scad(part=part, folder=folder)
    if not kwargs.get("force", False) and cached(output=output, fingerprint=current):
        return "cached"
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".build-", dir=output) as temporary:
        stage = Path(temporary)
        write_json(path=stage / "parameters.json", data=recipe)
        write_text(path=stage / "model_notes.md", text=part["model_note"] + "\n")
        meshes = {}
        measurements = {}
        for variant in recipe["variants"]:
            mesh = build_model(recipe=recipe, variant=variant)
            measurements[variant] = {}
            measurements[variant]["triangles"] = len(mesh.faces)
            measurements[variant]["watertight"] = bool(mesh.is_watertight)
            measurements[variant]["connected_solids"] = mesh.body_count
            measurements[variant]["dimensions_mm"] = mesh.extents.tolist()
            measurements[variant]["bounds_mm"] = mesh.bounds.tolist()
            measurements[variant]["volume_mm3"] = float(mesh.volume)
            export_scene(recipe=recipe, variant=variant, path=stage / f"model_{variant}.glb")
            export_scene(recipe=recipe, variant=variant, components=recipe["parameters"]["geometry_details"]["bare_pad_components"], path=stage / f"pad_{variant}.glb")
            export_views(mesh=mesh, p=recipe["parameters"], variant=variant, output=stage)
            # The shared renderer's second-material slot has a historical nylon name.
            # Adapt only the transient transfer metadata; canonical parts retain POM names.
            for metadata, component in zip(mesh.metadata["components"], recipe["parameters"]["components"]):
                if recipe["material_mapping"][component["material_key"]] == "insert_material":
                    metadata["name"] = "nylon_insert"
            meshes[variant] = mesh
        render_studio(meshes=meshes, p=recipe["parameters"], recipe=recipe, output=stage)
        artifacts = {}
        for file in sorted(stage.rglob("*")):
            if file.is_file():
                artifacts[file.relative_to(stage).as_posix()] = {"bytes": file.stat().st_size, "sha256": hashlib.sha256(file.read_bytes()).hexdigest()}
        manifest = {}
        manifest["schema_version"] = 1
        manifest["fingerprint"] = current
        manifest["models"] = measurements
        manifest["artifacts"] = artifacts
        for name in artifacts:
            destination = output / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            (stage / name).replace(destination)
        write_json(path=output / "manifest.json", data=manifest)
    return "generated"


def main(**kwargs):
    options = dict(kwargs)
    options["include_pads"] = True
    counts = {"generated": 0, "cached": 0}
    # Sequential by design: one Blender process fits the available GPU memory.
    for path, part in records(**options):
        if part["catalogue_schema"] != "oomp_bearing_pad_v5":
            continue
        result = generate_assets(part=part, folder=path.parent, force=kwargs.get("force", False))
        counts[result] += 1
        print(f"Wheel {result}: {part['size']}", flush=True)
    if sum(counts.values()):
        write_json(path=Path(kwargs.get("root", ROOT)) / "bearing_pad_model_build.json", data={"filter": kwargs.get("filter", ""), "counts": counts})
    return counts
