"""Wheel geometry, materials, population propagation and schema routing regressions."""
import copy
from pathlib import Path

import numpy as np
import pytest
import trimesh

from bearing_io import records
from bearing_model_geometry import build_model
from bearing_pad_model import export_scene
from bearing_pad_validation import validate_models
from working_oomp_declarations_bearing_pad import declarations
from working_oomp_populate import get_options
from working_oomp_populate_bearing_pad import populate_bearing_pad


@pytest.mark.parametrize("index", range(3))
def test_wheel_and_bare_pad_geometry_materials_units(index, tmp_path):
    part = populate_bearing_pad(declaration=declarations()[index])
    recipe = part["three_d_model_details"]
    before = copy.deepcopy(recipe)
    triangle_counts = []
    for variant in recipe["variants"]:
        mesh = build_model(recipe=recipe, variant=variant)
        assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0
        assert mesh.body_count == 8  # wheel + 2 * (inner race, outer race, closure) + spacer
        d = part["dimensions_mm"]
        np.testing.assert_allclose(mesh.extents, [d["outside"], d["outside"], d["width"]])
        assert np.linalg.norm(mesh.vertices[:, :2], axis=1).min() == pytest.approx(d["bore"] / 2)
        triangle_counts.append(len(mesh.faces))
        export_scene(recipe=recipe, variant=variant, path=tmp_path / f"model_{variant}.glb")
        export_scene(recipe=recipe, variant=variant, path=tmp_path / f"pad_{variant}.glb", components=recipe["parameters"]["geometry_details"]["bare_pad_components"])
        scene = trimesh.load(tmp_path / f"model_{variant}.glb", force="scene")
        np.testing.assert_allclose(scene.extents, mesh.extents[[0, 2, 1]] * .001, atol=3e-8)
        validate_models(part=part, output=tmp_path, variant=variant, scene=scene)
    assert triangle_counts[1] < triangle_counts[0] / 2
    assert recipe == before
    assert not list(tmp_path.glob("*.stl"))


def test_changed_supplier_body_reaches_model_drawing_and_scad_recipe():
    declaration = declarations()[0]
    declaration["pad"]["outside_mm"] = 25
    declaration["pad"]["width_mm"] = 10.5
    part = populate_bearing_pad(declaration=declaration)
    recipe = part["three_d_model_details"]
    mesh = build_model(recipe=recipe, variant="display")
    assert mesh.extents[0] == 25
    assert part["svg_details"]["dimensions_mm"]["outside"] == 25
    assert part["svg_details"]["pad_width_mm"] == 10.5
    assert part["svg_details"]["components"] == recipe["parameters"]["components"]
    assert part["oobb_details"]["components"] == recipe["parameters"]["components"]
    assert "25" in part["label_details"]["dimensions"]


def test_single_dual_count_contract_rejects_contradiction():
    declaration = declarations()[0]
    declaration["bearing"]["count"] = 1
    with pytest.raises(ValueError, match="single/dual"):
        populate_bearing_pad(declaration=declaration)
    # A future single-bearing declaration can be modelled, but is not sold as a sourced SKU.
    declaration["bearing"]["arrangement"] = "single"
    part = populate_bearing_pad(declaration=declaration)
    assert len(part["three_d_model_details"]["parameters"]["components"]) == 4


def test_filtered_pipeline_materializes_new_schema_and_isolates_legacy_builder(tmp_path):
    import working_oomp_populate
    import working_bearing_records
    working_oomp_populate.main(root=tmp_path, filter="bearing_pad")
    assert working_bearing_records.main(root=tmp_path, filter="bearing_pad") == 3
    assert list(records(root=tmp_path)) == []
    assert len(list(records(root=tmp_path, include_pads=True))) == 3
    assert len(get_options(filter="bearing_pad")) == 3
