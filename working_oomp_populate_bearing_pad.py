"""Resolve every wheel component, material, drawing and render input during populate."""
import copy
from mechanical_model_render import presentation_defaults


def annulus(**kwargs):
    inside = kwargs["inside"] / 2
    outside = kwargs["outside"] / 2
    low = kwargs["low"]
    high = kwargs["high"]
    component = {}
    component["name"] = kwargs["name"]
    component["shape"] = "revolved_profile"
    component["material_key"] = kwargs["material_key"]
    component["profile_mm"] = [[inside, low], [outside, low], [outside, high], [inside, high], [inside, low]]
    return component


def populate_bearing_pad(**kwargs):
    declaration = copy.deepcopy(kwargs["declaration"])
    bearing = declaration["bearing"]
    pad = declaration["pad"]
    spacer = declaration["spacer"]
    count = bearing["count"]
    if count not in [1, 2] or bearing["arrangement"] != {1: "single", 2: "dual"}[count]:
        raise ValueError("Bearing count must agree with single/dual arrangement")
    if not 0 < bearing["bore_mm"] < bearing["outside_mm"] < pad["outside_mm"]:
        raise ValueError("Invalid bearing-pad envelope")
    if min(bearing["width_mm"], pad["width_mm"], spacer["width_mm"]) <= 0:
        raise ValueError("Widths must be positive")

    # Stage 1: requested taxonomy, independently searchable size/count/ID and tags.
    part = {}
    part["catalogue_schema"] = "oomp_bearing_pad_v5"
    part["oomp_id"] = declaration["oomp_id"]
    part["id"] = part["oomp_id"]
    part["taxonomy_1"] = "bearing"
    part["taxonomy_2"] = "bearing_pad"
    part["taxonomy_3"] = "linear"
    part["taxonomy_4"] = "2020_aluminium_extrusion"
    part["taxonomy_5"] = bearing["designation"].lower().replace("-", "_") + "_" + bearing["arrangement"]
    part["taxonomy_6"] = f"{bearing['bore_mm']:g}_mm_id"
    part["taxonomy_7"] = declaration["slug"].split("_mm_id_", 1)[1]
    part["extra_tags"] = declaration["extra_tags"]
    part["size"] = declaration["size"]
    part["name"] = declaration["name"]
    part["name_proper"] = part["name"]
    part["series"] = "2020_v_slot_wheels"
    part["family"] = "linear_bearing_pad"
    part["directory"] = "parts/" + part["oomp_id"]
    part["bearing_details"] = bearing
    part["pad_dimensions_mm"] = pad
    part["spacer_details"] = spacer
    part["compatibility"] = declaration["compatibility"]

    # Stage 2: body versus assembled envelope. Assembly width is derived, not sourced.
    stack = count * bearing["width_mm"] + (count - 1) * spacer["width_mm"]
    width = max(stack, pad["width_mm"])
    outside = pad["outside_mm"]
    bore = bearing["bore_mm"]
    dimensions = {}
    dimensions["bore"] = bore
    dimensions["outside"] = outside
    dimensions["width"] = width
    part["dimensions_mm"] = dimensions
    part["assembly_width_authority"] = "derived from bearing count, bearing widths and declared internal spacer assumption"
    part["dimension_authority"] = "supplier_nominal_body_and_bearing_dimensions"
    part["source_checked"] = declaration["source_checked"]
    part["sources"] = declaration["sources"]
    part["evidence_note"] = declaration["evidence_note"]
    part["availability_note"] = declaration["availability_note"]
    part["model_note"] = "Reference assembly, not manufacturing CAD. Wheel shoulders, bearing face splits and internal support are illustrative. Body and assembly widths differ; spacer assumptions are explicit."
    part["closure"] = bearing["designation"]

    # Stage 3: explicit radial/Z polygons; all downstream backends only consume these.
    geometry = {}
    geometry["profile"] = declaration["profile"]
    geometry["bearing_face_split_fraction"] = 0.22
    geometry["bearing_face_recess_mm"] = 0.12
    geometry["bearing_split_gap_mm"] = 0.025
    geometry["support_lip_radial_mm"] = 0.35
    geometry["assembled_seat_mm"] = bearing["outside_mm"]
    geometry["seat_note"] = "Assembly uses nominal bearing OD; bare pad retains supplier seat. No elastic press-fit deformation is simulated."
    radius = outside / 2
    seat = geometry["assembled_seat_mm"] / 2
    z0 = (width - pad["width_mm"]) / 2
    z1 = z0 + pad["width_mm"]
    axial = declaration["profile"]["shoulder_axial_mm"]
    radial = declaration["profile"]["shoulder_radial_mm"]
    lip = geometry["support_lip_radial_mm"]
    if not 0 < axial < pad["width_mm"] / 2 or not 0 < radial < radius - seat:
        raise ValueError("Illustrative wheel shoulders would intersect the bearing seat")
    stack_low = (width - stack) / 2
    gap_low = stack_low + bearing["width_mm"]
    gap_high = gap_low + spacer["width_mm"]
    outer_profile = [[radius - radial, z0], [radius, z0 + axial], [radius, z1 - axial], [radius - radial, z1]]
    inner_profile = [[seat, z1]]
    if count == 2:
        inner_profile += [[seat, gap_high], [seat - lip, gap_high], [seat - lip, gap_low], [seat, gap_low]]
    inner_profile += [[seat, z0], outer_profile[0]]
    component = {}
    component["name"] = "wheel_body"
    component["shape"] = "revolved_profile"
    component["material_key"] = "pom"
    component["profile_mm"] = outer_profile + inner_profile
    components = [component]
    bare_component = copy.deepcopy(component)
    # The bare-body seat dimension is deliberately different from the assembled fit.
    correction = (pad["seat_mm"] - geometry["assembled_seat_mm"]) / 2
    for point in bare_component["profile_mm"][len(outer_profile):-1]:
        point[0] += correction
    geometry["bare_pad_components"] = [bare_component]
    ring = (bearing["outside_mm"] - bore) * geometry["bearing_face_split_fraction"]
    gap = geometry["bearing_split_gap_mm"]
    recess = geometry["bearing_face_recess_mm"]
    for index in range(count):
        low = stack_low + index * (bearing["width_mm"] + spacer["width_mm"])
        high = low + bearing["width_mm"]
        components.append(annulus(name=f"bearing_{index + 1}_inner_race", material_key="steel", inside=bore, outside=bore + ring, low=low, high=high))
        components.append(annulus(name=f"bearing_{index + 1}_outer_race", material_key="steel", inside=bearing["outside_mm"] - ring, outside=bearing["outside_mm"], low=low, high=high))
        components.append(annulus(name=f"bearing_{index + 1}_closure", material_key="pom" if "2RS" in bearing["designation"] else "steel", inside=bore + ring + gap, outside=bearing["outside_mm"] - ring - gap, low=low + recess, high=high - recess))
    if count == 2:
        components.append(annulus(name="internal_spacer", material_key="steel", inside=spacer["bore_mm"], outside=spacer["outside_mm"], low=gap_low, high=gap_high))

    # Stage 4: independent material assignments and complete persisted studio settings.
    parameters = copy.deepcopy(dimensions)
    parameters["identity"] = part["oomp_id"]
    parameters["specification"] = part["size"]
    parameters["characteristic_dimension_mm"] = max(outside, width)
    parameters["characteristic_dimension_basis"] = "maximum reference assembly envelope dimension"
    parameters["components"] = components
    parameters["geometry_details"] = geometry
    recipe = {}
    recipe["schema_version"] = 1
    recipe["generator"] = "bearing_pad"
    recipe["parameters"] = parameters
    recipe["model_formats"] = ["glb"]
    recipe["modelling_note"] = part["model_note"]
    recipe["variants"] = {}
    recipe["variants"]["full"] = {}
    recipe["variants"]["full"]["angular_segments"] = 128
    recipe["variants"]["display"] = {}
    recipe["variants"]["display"]["angular_segments"] = 32
    recipe["views"] = ["isometric", "front", "back", "left", "right", "top", "bottom"]
    presentation = presentation_defaults(family="bearing", finish="satin")
    for key, value in presentation.items():
        recipe[key] = copy.deepcopy(value)
    recipe["material"]["name"] = "Illustrative bearing and spacer metal"
    recipe["material"]["roughness"] = 0.24
    recipe["insert_material"] = copy.deepcopy(recipe["material"])
    recipe["insert_material"]["name"] = "Black POM wheel / dark closure approximation"
    recipe["insert_material"]["base_colour_srgb"] = [0.055, 0.06, 0.065]
    recipe["insert_material"]["metallic"] = 0.0
    recipe["insert_material"]["roughness"] = 0.3
    recipe["insert_material"]["coat_weight"] = 0.025
    recipe["insert_material"]["microtexture_height_um"] = 0.25
    recipe["insert_material"]["note"] = "Black acetal visual approximation; dark rubber seals share this preview material only."
    recipe["studio"]["low_samples"] = 24
    recipe["studio"]["high_samples"] = 48
    recipe["material_mapping"] = {}
    recipe["material_mapping"]["steel"] = "material"
    recipe["material_mapping"]["pom"] = "insert_material"
    recipe["glb_transform"] = [[0.001, 0, 0, 0], [0, 0, 0.001, 0], [0, -0.001, 0, 0], [0, 0, 0, 1]]
    part["three_d_model_details"] = recipe
    part["oobb_type"] = "bearing_pad"
    part["oobb_details"] = {}
    part["oobb_details"]["oobb_type"] = "bearing_pad"
    part["oobb_details"]["run_scad"] = True
    part["oobb_details"]["run_solidcraft"] = False
    part["oobb_details"]["angular_segments"] = 128
    part["oobb_details"]["components"] = copy.deepcopy(components)
    part["oobb_details"]["bare_pad_components"] = copy.deepcopy(geometry["bare_pad_components"])
    part["oobb_details"]["materials"] = {}
    part["oobb_details"]["materials"]["steel"] = copy.deepcopy(recipe["material"])
    part["oobb_details"]["materials"]["pom"] = copy.deepcopy(recipe["insert_material"])

    # Stage 5: dimensions, drawing styles, layout and label content are frozen here.
    populate_presentation(part=part)
    return part


def populate_presentation(**kwargs):
    part = kwargs["part"]
    dimensions = part["dimensions_mm"]
    bore = dimensions["bore"]
    outside = dimensions["outside"]
    width = dimensions["width"]
    drawing = {}
    drawing["svg_name"] = "bearing_dimension"
    drawing["title"] = part["size"] + " / V-SLOT WHEEL"
    drawing["family"] = part["family"].replace("_", " ").upper()
    drawing["dimensions_mm"] = copy.deepcopy(dimensions)
    drawing["sheet_width_mm"] = 297
    drawing["sheet_height_mm"] = 210
    drawing["ink"] = "#183336"
    drawing["accent"] = "#147d83"
    drawing["muted"] = "#61767a"
    drawing["paper"] = "#ffffff"
    drawing["race_face_fill"] = "#edf3f3"
    drawing["inner_race_face_outside_mm"] = bore + (part["bearing_details"]["outside_mm"] - bore) * 0.22
    drawing["outer_race_face_inside_mm"] = part["bearing_details"]["outside_mm"]
    drawing["line_width_mm"] = 0.45
    drawing["font_family"] = "Helvetica"
    drawing["dimension_font_mm"] = 4
    drawing["title_font_mm"] = 6
    drawing["front_centre_mm"] = [79, 103]
    drawing["side_centre_mm"] = [211, 103]
    drawing["max_view_width_mm"] = 78
    drawing["max_side_width_mm"] = 55
    drawing["dimension_offset_mm"] = 12
    drawing["arrow_size_mm"] = 2
    drawing["note"] = "Nominal dimensions in mm. Illustration only; no tolerances or fit allowances."
    drawing["authority"] = part["dimension_authority"].replace("_", " ")
    drawing["internal_note"] = "Open presentation; internal races and balls are illustrative. Retainers omitted."
    drawing["layout"] = {}
    drawing["layout"]["left_margin_mm"] = 14
    drawing["layout"]["right_margin_mm"] = 283
    drawing["layout"]["title_y_mm"] = 22
    drawing["layout"]["family_y_mm"] = 33
    drawing["layout"]["family_font_mm"] = 3.5
    drawing["layout"]["brand"] = "OOMP / BEARINGS"
    drawing["layout"]["brand_font_mm"] = 3.5
    drawing["layout"]["header_rule_y_mm"] = 40
    drawing["layout"]["view_caption_y_mm"] = 173
    drawing["layout"]["view_caption_font_mm"] = 3
    drawing["layout"]["front_caption"] = "FRONT VIEW"
    drawing["layout"]["side_caption"] = "SIDE VIEW"
    drawing["layout"]["footer_rule_y_mm"] = 180
    drawing["layout"]["note_y_mm"] = 187
    drawing["layout"]["internal_note_y_mm"] = 194
    drawing["layout"]["note_font_mm"] = 3.2
    drawing["layout"]["source_y_mm"] = 202
    drawing["layout"]["source_font_mm"] = 3
    drawing["layout"]["source_prefix"] = "SOURCE: "
    drawing["layout"]["scale_prefix"] = "A4 / scale"
    drawing["dimension_style"] = {}
    drawing["dimension_style"]["line_width_mm"] = 0.25
    drawing["dimension_style"]["arrow_half_width_ratio"] = 0.3
    drawing["dimension_style"]["text_gap_mm"] = 2
    drawing["dimension_style"]["extension_mm"] = 2
    drawing["dimension_style"]["width_extension_mm"] = 3
    drawing["dimension_style"]["centre_extension_mm"] = 5
    drawing["dimension_style"]["dash_pattern_mm"] = [2, 1]
    drawing["dimension_style"]["flange_leader_offset_mm"] = [-13, 11]
    drawing["dimension_style"]["flange_text_offset_mm"] = [-13, 16]
    drawing["dimension_style"]["flange_font_mm"] = 3.5
    drawing["outline"] = {}
    drawing["outline"]["ink"] = "black"
    drawing["outline"]["line_width_mm"] = 0.1
    part["svg_details"] = drawing
    part["label_details"] = {}
    part["label_details"]["size"] = part["size"]
    part["label_details"]["dimensions"] = f"{bore:g} x {outside:g} x {width:g} mm"
    part["label_details"]["formats_mm"] = [[76.2, 50.8], [38.1, 25.4]]
    part["label_details"]["ink"] = drawing["ink"]
    part["label_details"]["accent"] = drawing["accent"]
    part["label_details"]["paper"] = drawing["paper"]
    part["label_details"]["font_family"] = drawing["font_family"]
    part["label_details"]["view_box_mm"] = [0, 0, 76.2, 50.8]
    part["label_details"]["file_stems"] = ["label_bearing_3x2", "label_bearing_1_5x1"]
    part["label_details"]["brand"] = "OOMP / BEARING"
    part["label_details"]["brand_position_mm"] = [5, 10]
    part["label_details"]["brand_font_mm"] = 3
    part["label_details"]["size_position_mm"] = [5, 29]
    part["label_details"]["size_font_mm"] = 4.7
    part["label_details"]["dimensions_position_mm"] = [5, 42]
    part["label_details"]["dimensions_font_mm"] = 4

    drawing["internal_note"] = "Shoulders and bearing face details illustrative; assembly width includes declared spacer."
    drawing["authority"] = "Supplier body / bearing dimensions; assembly derived"
    drawing["pad_width_mm"] = part["pad_dimensions_mm"]["width_mm"]
    drawing["pad_seat_mm"] = part["pad_dimensions_mm"]["seat_mm"]
    drawing["components"] = copy.deepcopy(part["three_d_model_details"]["parameters"]["components"])
    drawing["component_fills"] = {"pom": "#29363a", "steel": "#dce6e7"}
    drawing["front_rings"] = []
    bearing = part["bearing_details"]
    face_split = part["three_d_model_details"]["parameters"]["geometry_details"]["bearing_face_split_fraction"]
    ring_width = (bearing["outside_mm"] - bore) * face_split
    for diameter, fill in [
        (outside, drawing["component_fills"]["pom"]),
        (bearing["outside_mm"], drawing["component_fills"]["steel"]),
        (bearing["outside_mm"] - ring_width, drawing["component_fills"]["pom"] if "2RS" in bearing["designation"] else drawing["component_fills"]["steel"]),
        (bore + ring_width, drawing["component_fills"]["steel"]),
        (bore, drawing["paper"]),
    ]:
        face = {}
        face["diameter_mm"] = diameter
        face["fill"] = fill
        drawing["front_rings"].append(face)
    drawing["layout"]["side_caption"] = "AXIAL SECTION / ILLUSTRATIVE PROFILE"
    drawing["pad_width_dimension_y_mm"] = 52
    drawing["seat_note_position_mm"] = [79, 160]
    drawing["body_note_position_mm"] = [211, 160]
    part["readme_details"] = {}
    part["readme_details"]["title"] = part["name"] + " / " + part["size"]
    part["readme_details"]["description"] = part["compatibility"]
