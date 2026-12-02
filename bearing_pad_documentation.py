"""Readable wheel records with supplier evidence and separate pad/assembly downloads."""
from working_bearing_documentation import managed


def part_page(**kwargs):
    part = kwargs["part"]
    folder = kwargs["folder"]
    b = part["bearing_details"]
    p = part["pad_dimensions_mm"]
    d = part["dimensions_mm"]
    lines = ["# " + part["readme_details"]["title"], "", part["compatibility"], "",
             "| Assembled wheel | Isometric view |", "| --- | --- |",
             "| ![Black POM wheel and bearings](three_d_model/render_product_low.png) | ![Assembled wheel](three_d_model/render_low.png) |", "",
             "## Dimensions and identity", "", "**OOMP ID:** `" + part["oomp_id"] + "`", "",
             "Taxonomy: `bearing / bearing_pad / linear / 2020_aluminium_extrusion / " + part["taxonomy_5"] + " / " + part["taxonomy_6"] + " / " + part["taxonomy_7"] + "`.", "",
             "| Property | Value |", "| --- | --- |",
             f"| Bearings | {b['count']} x {b['designation']} ({b['arrangement']}) |",
             f"| Each bearing: ID x OD x width | {b['bore_mm']:g} x {b['outside_mm']:g} x {b['width_mm']:g} mm |",
             f"| Black pad OD x body width | {p['outside_mm']:g} x {p['width_mm']:g} mm |",
             f"| Uninstalled pad seat | {p['seat_mm']:g} mm" + (f" +/- {p['seat_tolerance_mm']:g} mm" if 'seat_tolerance_mm' in p else " (nominal)") + " |",
             f"| Assembled axle bore | {d['bore']:g} mm |",
             f"| Model assembly width | {d['width']:g} mm (derived, including spacer) |", "",
             "`single` and `dual` describe bearing count, independently of the V-shaped running profile. These sourced variants are all dual-bearing.", "",
             "Tags: " + ", ".join("`" + tag + "`" for tag in part["extra_tags"]) + ".", "",
             "## Drawing", "", "![Dimensioned wheel face and section](working_dimension.svg)", "",
             "[A4 dimension sheet](working_dimension_a4.pdf) · [1:1 assembly outline](working_svg.svg)", "",
             "## Models and rendering", "", part["model_note"], "",
             part["pad_dimensions_mm"]["seat_authority"] + ". " + part["three_d_model_details"]["parameters"]["geometry_details"]["seat_note"], "",
             "Spacer: " + part["spacer_details"]["authority"] + ". Assembly width: " + part["assembly_width_authority"] + ".", "",
             "| Asset | Full | Lightweight |", "| --- | --- | --- |",
             "| Complete assembly (GLB) | [Download](three_d_model/model_full.glb) | [Download](three_d_model/model_display.glb) |",
             "| Black pad only (GLB) | [Download](three_d_model/pad_full.glb) | [Download](three_d_model/pad_display.glb) |", "",
             "GLB: metres, Y-up, separate named material components. SCAD: millimetres. No retained STL files.", "",
             "[Assembly SCAD](3dpr.scad) · [Pad-only SCAD](pad_only.scad) · [Blender studio](three_d_model/studio.blend)", "",
             "[Product render / 2048 px](three_d_model/render_product_high.png) · [Isometric / 2048 px](three_d_model/render_high.png)", "",
             "[Model recipe](three_d_model/parameters.json) · [Artifact manifest](three_d_model/manifest.json)", "",
             "[Large label](label_bearing_3x2.pdf) · [Small label](label_bearing_1_5x1.pdf)", "",
             "| Quality | Isometric | Front | Back | Left | Right | Top | Bottom |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for variant in ["full", "display"]:
        lines.append("| " + variant + " | " + " | ".join(f"[{view}](three_d_model/{variant}/{view}.svg)" for view in part["three_d_model_details"]["views"]) + " |")
    lines += ["", "## Source evidence", "", "Reviewed " + part["source_checked"] + ". " + part["evidence_note"], "", part["availability_note"], ""]
    lines += [f"- [Supplier source {index}]({url})" for index, url in enumerate(part["sources"], 1)]
    lines += ["", "[Research and selection notes](../../source_file/bearing_pad/README.md) · [Verbose declarations](../../working_oomp_declarations_bearing_pad.py) · [Population stages](../../working_oomp_populate_bearing_pad.py)", "",
              "## Assembly context", "", "The preview includes the wheel body, two bearing envelopes and an internal spacer. Axle bolt, eccentric nut, external standoff, carriage and extrusion are not included. Rail profile and carriage spacing must match the purchased wheel; bearing count does not specify a single-V or double-V profile.", "",
              "[Wheel catalogue](../../navigation/2020_v_slot_wheels/README.md) · [Complete metadata](working.yaml)"]
    managed(path=folder / "README.md", body="\n".join(lines))
