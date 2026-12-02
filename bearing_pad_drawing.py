"""Wheel face and axial section, using only geometry and styles resolved at populate."""
import xml.etree.ElementTree as ET
from working_bearing_drawing import drawing_svg as bearing_drawing_svg, dimension, text

NS = "http://www.w3.org/2000/svg"


def drawing_svg(**kwargs):
    s = kwargs["settings"]
    d = s["dimensions_mm"]
    svg = ET.fromstring(bearing_drawing_svg(**kwargs))
    group = svg.find("{" + NS + "}g")
    scale = min(s["max_view_width_mm"] / d["outside"], s["max_side_width_mm"] / d["width"])
    sx, sy = s["side_centre_mm"]
    circles = group.findall("{" + NS + "}circle")
    position = list(group).index(circles[0])
    for circle in circles:
        group.remove(circle)
    cx, cy = s["front_centre_mm"]
    for index, ring in enumerate(s["front_rings"]):
        circle = ET.Element("{" + NS + "}circle", cx=str(cx), cy=str(cy), r=str(ring["diameter_mm"] * scale / 2), fill=ring["fill"])
        group.insert(position + index, circle)
    # Replace the generic rectangular side envelope with the actual populated sections.
    group.remove(group.find("{" + NS + "}rect"))
    for component in s["components"]:
        for sign in [-1, 1]:
            points = [(sx + (z - d["width"] / 2) * scale, sy + sign * radius * scale) for radius, z in component["profile_mm"]]
            ET.SubElement(group, "{" + NS + "}polygon", points=" ".join(f"{x:.4f},{y:.4f}" for x, y in points), fill=s["component_fills"][component["material_key"]])
    y = s["pad_width_dimension_y_mm"]
    half = s["pad_width_mm"] * scale / 2
    group.append(ET.fromstring('<g xmlns="' + NS + '">' + dimension(a=[sx - half, y], b=[sx + half, y], label=f'Pad B {s["pad_width_mm"]:g}', settings=s) + '</g>'))
    for position, value in [(s["seat_note_position_mm"], f'Bare pad seat: {s["pad_seat_mm"]:g} mm'), (s["body_note_position_mm"], f'Assembly B: {d["width"]:g} mm (derived)')]:
        group.append(ET.fromstring('<g xmlns="' + NS + '">' + text(x=position[0], y=position[1], value=value, size=s["dimension_font_mm"], colour=s["accent"]) + '</g>'))
    return ET.tostring(svg, encoding="unicode") + "\n"
