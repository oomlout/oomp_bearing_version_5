"""Write editable OpenSCAD from populated bearing components."""
from bearing_io import records
from bearing_model_geometry import write_scad


def main(**kwargs):
    count = 0
    options = dict(kwargs)
    options["include_pads"] = True
    for path, part in records(**options):
        if part["catalogue_schema"] == "oomp_bearing_pad_v5":
            from bearing_pad_model import write_scad as pad_scad
            pad_scad(part=part, folder=path.parent)
        else:
            write_scad(part=part, folder=path.parent)
        count += 1
    print(f"Wrote {count} bearing SCAD recipes", flush=True)
    return count
