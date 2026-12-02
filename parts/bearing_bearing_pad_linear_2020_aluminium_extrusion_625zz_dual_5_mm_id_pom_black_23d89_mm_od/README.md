<!-- bearing-catalogue:start -->
# Ender-style POM V-slot wheel / 625ZZ dual 23.89

Supplier lists Ender 3/Pro/V2/MAX and other V-slot printers; check the purchased wheel and carriage.

| Assembled wheel | Isometric view |
| --- | --- |
| ![Black POM wheel and bearings](three_d_model/render_product_low.png) | ![Assembled wheel](three_d_model/render_low.png) |

## Dimensions and identity

**OOMP ID:** `bearing_bearing_pad_linear_2020_aluminium_extrusion_625zz_dual_5_mm_id_pom_black_23d89_mm_od`

Taxonomy: `bearing / bearing_pad / linear / 2020_aluminium_extrusion / 625zz_dual / 5_mm_id / pom_black_23d89_mm_od`.

| Property | Value |
| --- | --- |
| Bearings | 2 x 625ZZ (dual) |
| Each bearing: ID x OD x width | 5 x 16 x 5 mm |
| Black pad OD x body width | 23.89 x 10.23 mm |
| Uninstalled pad seat | 16 mm (nominal) |
| Assembled axle bore | 5 mm |
| Model assembly width | 11 mm (derived, including spacer) |

`single` and `dual` describe bearing count, independently of the V-shaped running profile. These sourced variants are all dual-bearing.

Tags: `ender_3`, `ender_3_pro`, `ender_3_v2`, `v_slot`, `pom`, `delrin`, `black`, `625zz`, `dual_bearing`.

## Drawing

![Dimensioned wheel face and section](working_dimension.svg)

[A4 dimension sheet](working_dimension_a4.pdf) · [1:1 assembly outline](working_svg.svg)

## Models and rendering

Reference assembly, not manufacturing CAD. Wheel shoulders, bearing face splits and internal support are illustrative. Body and assembly widths differ; spacer assumptions are explicit.

nominal bearing OD; interference allowance not established. Assembly uses nominal bearing OD; bare pad retains supplier seat. No elastic press-fit deformation is simulated.

Spacer: illustrative common 1 mm shim; supplier confirms spacer but gives no dimensions. Assembly width: derived from bearing count, bearing widths and declared internal spacer assumption.

| Asset | Full | Lightweight |
| --- | --- | --- |
| Complete assembly (GLB) | [Download](three_d_model/model_full.glb) | [Download](three_d_model/model_display.glb) |
| Black pad only (GLB) | [Download](three_d_model/pad_full.glb) | [Download](three_d_model/pad_display.glb) |

GLB: metres, Y-up, separate named material components. SCAD: millimetres. No retained STL files.

[Assembly SCAD](3dpr.scad) · [Pad-only SCAD](pad_only.scad) · [Blender studio](three_d_model/studio.blend)

[Product render / 2048 px](three_d_model/render_product_high.png) · [Isometric / 2048 px](three_d_model/render_high.png)

[Model recipe](three_d_model/parameters.json) · [Artifact manifest](three_d_model/manifest.json)

[Large label](label_bearing_3x2.pdf) · [Small label](label_bearing_1_5x1.pdf)

| Quality | Isometric | Front | Back | Left | Right | Top | Bottom |
| --- | --- | --- | --- | --- | --- | --- | --- |
| full | [isometric](three_d_model/full/isometric.svg) | [front](three_d_model/full/front.svg) | [back](three_d_model/full/back.svg) | [left](three_d_model/full/left.svg) | [right](three_d_model/full/right.svg) | [top](three_d_model/full/top.svg) | [bottom](three_d_model/full/bottom.svg) |
| display | [isometric](three_d_model/display/isometric.svg) | [front](three_d_model/display/front.svg) | [back](three_d_model/display/back.svg) | [left](three_d_model/display/left.svg) | [right](three_d_model/display/right.svg) | [top](three_d_model/display/top.svg) | [bottom](three_d_model/display/bottom.svg) |

## Source evidence

Reviewed 2026-11-20. Richvalsky SKU 4300 lists two 625ZZ and a brass spacer. Its detailed table gives 23.89 x 16 x 10.23 mm; prose rounds to 24 x 16 x 10. Makeralot WH16003 corroborates 23.89 x 10.23 mm and two 625ZZ.

Richvalsky displayed 9 in stock on the review date; Makeralot has an orderable listing. Stock is a dated observation.

- [Supplier source 1](https://www.richvalsky.cz/pom-pojezdove-kolecko-s-loziskem-pro-3d-tiskarny-do-v-slot-profilu--s-drazkou/)
- [Supplier source 2](https://makeralot.com/product/pom-v-slot-wheel-with-bearings/)

[Research and selection notes](../../source_file/bearing_pad/README.md) · [Verbose declarations](../../working_oomp_declarations_bearing_pad.py) · [Population stages](../../working_oomp_populate_bearing_pad.py)

## Assembly context

The preview includes the wheel body, two bearing envelopes and an internal spacer. Axle bolt, eccentric nut, external standoff, carriage and extrusion are not included. Rail profile and carriage spacing must match the purchased wheel; bearing count does not specify a single-V or double-V profile.

[Wheel catalogue](../../navigation/2020_v_slot_wheels/README.md) · [Complete metadata](working.yaml)
<!-- bearing-catalogue:end -->
