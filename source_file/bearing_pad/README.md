# Black POM wheels for 2020 V-slot extrusion

Research reviewed **20 November 2026**. These are rotating wheels with inserted
radial ball bearings, used to create linear motion on V-slot extrusion. The
taxonomy is `bearing / bearing_pad / linear / 2020_aluminium_extrusion /
bearing-size-and-count / axle-ID / material-and-body-size`.

## Selected catalogue records

| Body OD x width | Bearings | Supplier evidence | Availability observed |
| --- | --- | --- | --- |
| 23.89 x 10.23 mm | Dual 625ZZ, 5 x 16 x 5 mm | [Richvalsky SKU 4300](https://www.richvalsky.cz/pom-pojezdove-kolecko-s-loziskem-pro-3d-tiskarny-do-v-slot-profilu--s-drazkou/), [Makeralot WH16003](https://makeralot.com/product/pom-v-slot-wheel-with-bearings/) | Richvalsky displayed 9 in stock; Makeralot has an orderable listing. |
| 24.4 x 10.23 mm | Dual 625-2RS, 5 x 16 x 5 mm | [Thingibox reference 1546](https://store.thingibox.com/en/ender-3/757-kit_POM_V-slot_wheel.html) | Conflicting stock messages; unconfirmed. |
| 15.23 x 8.8 mm | Dual MR105ZZ / supplier alias 105ZZ, 5 x 10 x 4 mm | [Plexishop kit](https://plexishop.it/en/bearings/7600-delrin-mini-v-wheels-kit-with-double-bearings.html), [ValueHobby bare bodies](https://valuehobby.com/openbuilds-delrin-mini-v-wheel.html) | Plexishop displayed 2 in stock and further supply in 4–7 days. |

These are dated supplier observations, not live inventory. Two common formats
have available listings; the distinct 24.4 mm size is retained with its unresolved
availability. No purchasing or shipping assumptions are made.

## Evidence decisions

- Richvalsky explicitly lists Ender 3/Pro/V2/MAX compatibility and two bearings.
  Its detailed size is 23.89 x 16 x 10.23 mm; prose rounds to 24 x 16 x 10.
  Makeralot independently lists the same detailed wheel envelope and bearing count.
- Thingibox's title says 625ZZ while its BOM specifies two 625-2RS and an
  8 x 5.2 x 1 mm washer. The declaration follows the BOM and retains the conflict.
  The 24.4 mm diameter is a distinct supplier value, not a correction of 23.89 mm.
- ValueHobby specifies the mini body's 9.974 +/- 0.026 mm uninstalled seat.
  Plexishop supplies the two-bearing construction and 5 x 10 x 4 mm bearing size.
  Its 6.35 mm external standoff is **not** the internal bearing spacer.
- [AvalonTech's mini kit](https://avalontech.jp/product/da02/) specifies an internal
  8 x 5 x 1 mm shim. It is a transparent polycarbonate kit; only the common shim
  arrangement is used as an explicitly marked reference assumption for the POM
  mini assembly. Material and exact SKU are not conflated.
- [Turtle3D's solid wheel listing](https://www.turtle3d.com/en/179/78/openbuilds-solid-wheel)
  describes a flat running surface with V-shaped shoulders. The model uses that
  general profile class, with illustrative bevel lengths, not a dimensioned
  manufacturer contact profile. A concave V-groove wheel is a separate geometry.

## Single versus dual

Here `single`/`dual` means **one/two bearing inserts per wheel**, independently of
wheel profile. Every selected kit explicitly specifies two. A supplier guide
mentions single-bearing wheels, but research did not establish an available
2020-compatible SKU with reliable dimensions and construction. No speculative
single-bearing catalogue part has been invented. Population supports both counts
for a future sourced declaration.

## Model boundaries

The black pad-only GLB/SCAD and the complete reference assembly are separate
downloads. Body width is not bearing-stack width: two 5 mm bearings plus a 1 mm
shim give an 11 mm assembly; the mini reference stack is 9 mm. Those widths are
derived and do not claim measured supplier assembly dimensions. The standard
wheel's shim dimensions are a reference assumption because its supplier only
confirms the presence of a spacer.

The assembled pad uses nominal bearing OD at its seat; the uninstalled mini pad
retains its sourced seat diameter. Press-fit deformation is not simulated.
Shoulders, the central support lip, race face splits and closures are illustrative.
Hidden balls/cages, axle bolt, carriage, eccentric adjustment and rail are omitted.
Every chosen value and complete component polygon is saved by the populate stage;
model, drawing and render backends consume those records without inventing sizes.

V-slot is the relevant rail geometry: not every 2020 T-slot extrusion is suitable.
Mini wheels require matching carriage spacing and are not full-size Ender wheel
replacements. These models are for identification and layout, not toolpaths or a
validated fit/load specification.

[Browse generated wheels](../../navigation/2020_v_slot_wheels/README.md) ·
[Verbose declarations](../../working_oomp_declarations_bearing_pad.py) ·
[Population stages](../../working_oomp_populate_bearing_pad.py)
