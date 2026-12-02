"""Supplier-backed V-slot wheel declarations. Edit these verbose records first."""
import copy


def declarations(**kwargs):
    options = []

    # Stage 1: common Ender-style full-size wheel; detailed dimensions win over rounding.
    option = {}
    option["size"] = "625ZZ dual 23.89"
    option["slug"] = "625zz_dual_5_mm_id_pom_black_23d89_mm_od"
    option["name"] = "Ender-style POM V-slot wheel"
    option["bearing"] = {}
    option["bearing"]["designation"] = "625ZZ"
    option["bearing"]["count"] = 2
    option["bearing"]["arrangement"] = "dual"
    option["bearing"]["bore_mm"] = 5.0
    option["bearing"]["outside_mm"] = 16.0
    option["bearing"]["width_mm"] = 5.0
    option["pad"] = {}
    option["pad"]["outside_mm"] = 23.89
    option["pad"]["width_mm"] = 10.23
    option["pad"]["seat_mm"] = 16.0
    option["pad"]["seat_authority"] = "nominal bearing OD; interference allowance not established"
    option["pad"]["material"] = "POM / acetal (Delrin-type)"
    option["pad"]["colour"] = "black"
    option["profile"] = {}
    option["profile"]["type"] = "solid_v_bevelled_shoulders"
    option["profile"]["shoulder_axial_mm"] = 2.0
    option["profile"]["shoulder_radial_mm"] = 2.0
    option["profile"]["authority"] = "illustrative shoulder geometry; not manufacturer CAD"
    option["spacer"] = {}
    option["spacer"]["bore_mm"] = 5.2
    option["spacer"]["outside_mm"] = 8.0
    option["spacer"]["width_mm"] = 1.0
    option["spacer"]["authority"] = "illustrative common 1 mm shim; supplier confirms spacer but gives no dimensions"
    option["compatibility"] = "Supplier lists Ender 3/Pro/V2/MAX and other V-slot printers; check the purchased wheel and carriage."
    option["extra_tags"] = ["ender_3", "ender_3_pro", "ender_3_v2", "v_slot", "pom", "delrin", "black", "625zz", "dual_bearing"]
    option["source_checked"] = "2026-11-20"
    option["sources"] = [
        "https://www.richvalsky.cz/pom-pojezdove-kolecko-s-loziskem-pro-3d-tiskarny-do-v-slot-profilu--s-drazkou/",
        "https://makeralot.com/product/pom-v-slot-wheel-with-bearings/",
    ]
    option["evidence_note"] = "Richvalsky SKU 4300 lists two 625ZZ and a brass spacer. Its detailed table gives 23.89 x 16 x 10.23 mm; prose rounds to 24 x 16 x 10. Makeralot WH16003 corroborates 23.89 x 10.23 mm and two 625ZZ."
    option["availability_note"] = "Richvalsky displayed 9 in stock on the review date; Makeralot has an orderable listing. Stock is a dated observation."
    options.append(copy.deepcopy(option))

    # Stage 2: distinct supplier envelope, not silently merged into the 23.89 mm size.
    option = {}
    option["size"] = "625-2RS dual 24.4"
    option["slug"] = "625_2rs_dual_5_mm_id_pom_black_24d4_mm_od"
    option["name"] = "24.4 mm POM V-slot wheel"
    option["bearing"] = {}
    option["bearing"]["designation"] = "625-2RS"
    option["bearing"]["count"] = 2
    option["bearing"]["arrangement"] = "dual"
    option["bearing"]["bore_mm"] = 5.0
    option["bearing"]["outside_mm"] = 16.0
    option["bearing"]["width_mm"] = 5.0
    option["pad"] = {}
    option["pad"]["outside_mm"] = 24.4
    option["pad"]["width_mm"] = 10.23
    option["pad"]["seat_mm"] = 16.0
    option["pad"]["seat_authority"] = "nominal bearing OD; interference allowance not established"
    option["pad"]["material"] = "POM / acetal (Delrin-type)"
    option["pad"]["colour"] = "black"
    option["profile"] = {}
    option["profile"]["type"] = "solid_v_bevelled_shoulders"
    option["profile"]["shoulder_axial_mm"] = 2.0
    option["profile"]["shoulder_radial_mm"] = 2.0
    option["profile"]["authority"] = "illustrative shoulder geometry; not manufacturer CAD"
    option["spacer"] = {}
    option["spacer"]["bore_mm"] = 5.2
    option["spacer"]["outside_mm"] = 8.0
    option["spacer"]["width_mm"] = 1.0
    option["spacer"]["authority"] = "Thingibox bill of materials: 8 x 5.2 x 1 mm steel washer"
    option["compatibility"] = "Thingibox lists 2020 and 2040 V-slot profiles in its Ender 3 category; not a universal drop-in claim."
    option["extra_tags"] = ["ender_3_category", "v_slot", "pom", "delrin", "black", "625_2rs", "dual_bearing"]
    option["source_checked"] = "2026-11-20"
    option["sources"] = ["https://store.thingibox.com/en/ender-3/757-kit_POM_V-slot_wheel.html"]
    option["evidence_note"] = "Reference 1546 BOM specifies 24.4 x 10.23 mm, two 625-2RS (5 x 16 x 5 mm) and the 1 mm washer. The title/type says 625ZZ: closure is unresolved; this record follows the explicit BOM."
    option["availability_note"] = "Listing returned both Out-of-Stock and In stock 80 Items across retrieved versions; availability unconfirmed."
    options.append(copy.deepcopy(option))

    # Stage 3: mini format has different bearing seats and carriage geometry.
    option = {}
    option["size"] = "MR105ZZ dual 15.23"
    option["slug"] = "mr105zz_dual_5_mm_id_pom_black_15d23_mm_od"
    option["name"] = "Mini POM V-slot wheel"
    option["bearing"] = {}
    option["bearing"]["designation"] = "MR105ZZ"
    option["bearing"]["supplier_alias"] = "105ZZ"
    option["bearing"]["count"] = 2
    option["bearing"]["arrangement"] = "dual"
    option["bearing"]["bore_mm"] = 5.0
    option["bearing"]["outside_mm"] = 10.0
    option["bearing"]["width_mm"] = 4.0
    option["pad"] = {}
    option["pad"]["outside_mm"] = 15.23
    option["pad"]["width_mm"] = 8.8
    option["pad"]["seat_mm"] = 9.974
    option["pad"]["seat_tolerance_mm"] = 0.026
    option["pad"]["seat_authority"] = "supplier nominal uninstalled seat; assembled model uses 10 mm bearing envelope"
    option["pad"]["material"] = "POM / acetal (Delrin-type)"
    option["pad"]["colour"] = "black"
    option["profile"] = {}
    option["profile"]["type"] = "solid_v_bevelled_shoulders"
    option["profile"]["shoulder_axial_mm"] = 1.5
    option["profile"]["shoulder_radial_mm"] = 1.5
    option["profile"]["authority"] = "illustrative shoulder geometry; not manufacturer CAD"
    option["spacer"] = {}
    option["spacer"]["bore_mm"] = 5.0
    option["spacer"]["outside_mm"] = 8.0
    option["spacer"]["width_mm"] = 1.0
    option["spacer"]["authority"] = "reference assembly assumption from AvalonTech mini kit; black POM kit internal shim not dimensioned"
    option["compatibility"] = "Mini V-slot wheel for matching mini V plates; not a drop-in replacement for full-size Ender wheels. V-slot rail required, not arbitrary 2020 T-slot."
    option["extra_tags"] = ["mini_v_wheel", "v_slot", "pom", "delrin", "black", "mr105zz", "105zz", "dual_bearing"]
    option["source_checked"] = "2026-11-20"
    option["sources"] = [
        "https://plexishop.it/en/bearings/7600-delrin-mini-v-wheels-kit-with-double-bearings.html",
        "https://valuehobby.com/openbuilds-delrin-mini-v-wheel.html",
        "https://avalontech.jp/product/da02/",
    ]
    option["evidence_note"] = "Plexishop lists black Delrin and two 105ZZ (5 x 10 x 4 mm). ValueHobby VHB-AC-6206 gives body 15.23 x 8.8 mm and seat 9.974 +/- 0.026 mm. AvalonTech specifies a 1 mm internal shim for its polycarbonate mini kit; that material is not assigned to this POM record."
    option["availability_note"] = "Plexishop displayed 2 in stock, more in 4-7 days. ValueHobby displayed In Stock for bare bodies, alongside a generic waiting-list dialog."
    options.append(copy.deepcopy(option))

    for option in options:
        option["oomp_id"] = "bearing_bearing_pad_linear_2020_aluminium_extrusion_" + option["slug"]
    return options
