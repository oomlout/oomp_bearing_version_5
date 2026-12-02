// V-slot bearing pad; dimensions in millimetres.
// Reference assembly, not manufacturing CAD. Wheel shoulders, bearing face splits and internal support are illustrative. Body and assembly widths differ; spacer assumptions are explicit.
$fn = 128;

// wheel_body
color([0.055, 0.06, 0.065]) rotate_extrude() polygon(points=[[6.115, 0.09999999999999964], [7.615, 1.5999999999999996], [7.615, 7.4], [6.115, 8.9], [5.0, 8.9], [5.0, 5.0], [4.65, 5.0], [4.65, 4.0], [5.0, 4.0], [5.0, 0.09999999999999964], [6.115, 0.09999999999999964]]);
// bearing_1_inner_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[2.5, 0.0], [3.05, 0.0], [3.05, 4.0], [2.5, 4.0], [2.5, 0.0]]);
// bearing_1_outer_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[4.45, 0.0], [5.0, 0.0], [5.0, 4.0], [4.45, 4.0], [4.45, 0.0]]);
// bearing_1_closure
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[3.0625, 0.12], [4.4375, 0.12], [4.4375, 3.88], [3.0625, 3.88], [3.0625, 0.12]]);
// bearing_2_inner_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[2.5, 5.0], [3.05, 5.0], [3.05, 9.0], [2.5, 9.0], [2.5, 5.0]]);
// bearing_2_outer_race
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[4.45, 5.0], [5.0, 5.0], [5.0, 9.0], [4.45, 9.0], [4.45, 5.0]]);
// bearing_2_closure
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[3.0625, 5.12], [4.4375, 5.12], [4.4375, 8.88], [3.0625, 8.88], [3.0625, 5.12]]);
// internal_spacer
color([0.62, 0.65, 0.69]) rotate_extrude() polygon(points=[[2.5, 4.0], [4.0, 4.0], [4.0, 5.0], [2.5, 5.0], [2.5, 4.0]]);
