// V-slot bearing pad; dimensions in millimetres.
// Reference assembly, not manufacturing CAD. Wheel shoulders, bearing face splits and internal support are illustrative. Body and assembly widths differ; spacer assumptions are explicit.
$fn = 128;

// wheel_body
color([0.055, 0.06, 0.065]) rotate_extrude() polygon(points=[[9.945, 0.3849999999999998], [11.945, 2.385], [11.945, 8.615], [9.945, 10.615], [8.0, 10.615], [8.0, 6.0], [7.65, 6.0], [7.65, 5.0], [8.0, 5.0], [8.0, 0.3849999999999998], [9.945, 0.3849999999999998]]);
// bearing_1_inner_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[2.5, 0.0], [3.71, 0.0], [3.71, 5.0], [2.5, 5.0], [2.5, 0.0]]);
// bearing_1_outer_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[6.79, 0.0], [8.0, 0.0], [8.0, 5.0], [6.79, 5.0], [6.79, 0.0]]);
// bearing_1_closure
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[3.7225, 0.12], [6.7775, 0.12], [6.7775, 4.88], [3.7225, 4.88], [3.7225, 0.12]]);
// bearing_2_inner_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[2.5, 6.0], [3.71, 6.0], [3.71, 11.0], [2.5, 11.0], [2.5, 6.0]]);
// bearing_2_outer_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[6.79, 6.0], [8.0, 6.0], [8.0, 11.0], [6.79, 11.0], [6.79, 6.0]]);
// bearing_2_closure
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[3.7225, 6.12], [6.7775, 6.12], [6.7775, 10.88], [3.7225, 10.88], [3.7225, 6.12]]);
// internal_spacer
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[2.6, 5.0], [4.0, 5.0], [4.0, 6.0], [2.6, 6.0], [2.6, 5.0]]);
