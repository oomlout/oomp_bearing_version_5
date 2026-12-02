<!-- bearing-catalogue:start -->
# Mini POM V-slot wheel / MR105ZZ dual 15.23

Mini V-slot wheel for matching mini V plates; not a drop-in replacement for full-size Ender wheels. V-slot rail required, not arbitrary 2020 T-slot.

| Assembled wheel | Isometric view |
| --- | --- |
| ![Black POM wheel and bearings](three_d_model/render_product_low.png) | ![Assembled wheel](three_d_model/render_low.png) |

## Dimensions and identity

**OOMP ID:** `bearing_bearing_pad_linear_2020_aluminium_extrusion_mr105zz_dual_5_mm_id_pom_black_15d23_mm_od`

Taxonomy: `bearing / bearing_pad / linear / 2020_aluminium_extrusion / mr105zz_dual / 5_mm_id / pom_black_15d23_mm_od`.

| Property | Value |
| --- | --- |
| Bearings | 2 x MR105ZZ (dual) |
| Each bearing: ID x OD x width | 5 x 10 x 4 mm |
| Black pad OD x body width | 15.23 x 8.8 mm |
| Uninstalled pad seat | 9.974 mm +/- 0.026 mm |
| Assembled axle bore | 5 mm |
| Model assembly width | 9 mm (derived, including spacer) |

`single` and `dual` describe bearing count, independently of the V-shaped running profile. These sourced variants are all dual-bearing.

Tags: `mini_v_wheel`, `v_slot`, `pom`, `delrin`, `black`, `mr105zz`, `105zz`, `dual_bearing`.

## Drawing

![Dimensioned wheel face and section](working_dimension.svg)

[A4 dimension sheet](working_dimension_a4.pdf) · [1:1 assembly outline](working_svg.svg)

## Models and rendering

Reference assembly, not manufacturing CAD. Wheel shoulders, bearing face splits and internal support are illustrative. Body and assembly widths differ; spacer assumptions are explicit.

supplier nominal uninstalled seat; assembled model uses 10 mm bearing envelope. Assembly uses nominal bearing OD; bare pad retains supplier seat. No elastic press-fit deformation is simulated.

Spacer: reference assembly assumption from AvalonTech mini kit; black POM kit internal shim not dimensioned. Assembly width: derived from bearing count, bearing widths and declared internal spacer assumption.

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

Reviewed 2026-11-20. Plexishop lists black Delrin and two 105ZZ (5 x 10 x 4 mm). ValueHobby VHB-AC-6206 gives body 15.23 x 8.8 mm and seat 9.974 +/- 0.026 mm. AvalonTech specifies a 1 mm internal shim for its polycarbonate mini kit; that material is not assigned to this POM record.

Plexishop displayed 2 in stock, more in 4-7 days. ValueHobby displayed In Stock for bare bodies, alongside a generic waiting-list dialog.

- [Supplier source 1](https://plexishop.it/en/bearings/7600-delrin-mini-v-wheels-kit-with-double-bearings.html)
- [Supplier source 2](https://valuehobby.com/openbuilds-delrin-mini-v-wheel.html)
- [Supplier source 3](https://avalontech.jp/product/da02/)

[Research and selection notes](../../source_file/bearing_pad/README.md) · [Verbose declarations](../../working_oomp_declarations_bearing_pad.py) · [Population stages](../../working_oomp_populate_bearing_pad.py)

## Assembly context

The preview includes the wheel body, two bearing envelopes and an internal spacer. Axle bolt, eccentric nut, external standoff, carriage and extrusion are not included. Rail profile and carriage spacing must match the purchased wheel; bearing count does not specify a single-V or double-V profile.

[Wheel catalogue](../../navigation/2020_v_slot_wheels/README.md) · [Complete metadata](working.yaml)
<!-- bearing-catalogue:end -->
