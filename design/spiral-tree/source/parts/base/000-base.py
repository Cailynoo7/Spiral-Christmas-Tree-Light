# cell: base
import math
tree_body_reference_height=param("tree_body_reference_height_mm",300)
scale=tree_body_reference_height/360.5586710846502
base_d=110*scale
base_h=24*scale
tree_r=100*scale
rise=275*scale
start_z=85*scale
turns=param("turns",4.25)
first_rise=60*scale
tube_w=16*scale
tube_h=tube_w
phase_deg=param("spiral_phase_deg",90)
edge_r=.6*scale
wall=param("tube_wall",1.2)
joint_len=param("joint_length",5)
joint_gap=param("joint_clearance",.3)
stem_d=tube_w
stem_bore=max(10*scale,9.4)
stem_step=12*scale
count=32
terminal_pitch=86.72881858841839*scale
initial_pitch=18*scale
blend_lift=42*scale
transition_pitch=66*scale
intro_fraction=param("stem_blend_fraction",.12)
tip_end_side=4*scale
root_flange_side=24*scale
root_flange_t=2*scale
root_attach_depth=3*scale
def coil_point(v):
    q=turns*v
    angle=2*math.pi*q+math.radians(phase_deg)
    if q<=1:
        end_slope=(.82/(turns-1))/.18
        g=(3-end_slope)*q*q+(end_slope-2)*q*q*q
        radius=tree_r*(1-.18*g)
        z=initial_pitch*q+(3*first_rise-2*initial_pitch-transition_pitch)*q*q+(initial_pitch+transition_pitch-2*first_rise)*q*q*q
    else:
        s=(q-1)/(turns-1)
        radius=tree_r*.82*(1-s)
        remaining=rise-first_rise
        a=transition_pitch*(turns-1)/remaining
        b=terminal_pitch*(turns-1)/remaining
        z=first_rise+remaining*(a*s+(3-2*a-b)*s*s+(a+b-2)*s*s*s)
    return Vector(radius*math.cos(angle),radius*math.sin(angle),start_z+z)
def coil_frame(v):
    eps=.000001
    tang=(coil_point(min(1,v+eps))-coil_point(max(0,v-eps))).normalized()
    return Plane(origin=coil_point(v),x_dir=Vector(tang.Y,-tang.X,0).normalized(),z_dir=tang)
blend_start=Vector(0,0,base_h+2*stem_step)
blend_end=coil_point(0)
blend_controls=[blend_start,blend_start+Vector(0,0,blend_lift),blend_end-coil_frame(0).z_dir*(70*scale),blend_end]
def intro_point(t):
    return blend_controls[0]*(1-t)**3+blend_controls[1]*3*t*(1-t)**2+blend_controls[2]*3*t*t*(1-t)+blend_controls[3]*t**3
def intro_tangent(t):
    return ((blend_controls[1]-blend_controls[0])*3*(1-t)**2+(blend_controls[2]-blend_controls[1])*6*(1-t)*t+(blend_controls[3]-blend_controls[2])*3*t*t).normalized()
def rotate_vec(v,k,angle):
    return v*math.cos(angle)+k.cross(v)*math.sin(angle)+k*k.dot(v)*(1-math.cos(angle))
assert all(intro_tangent(j/128).Z>0 for j in range(129)), 'Stem-to-coil blend must rise continuously'
intro_axes=[Vector(1,0,0)]
prev_t=intro_tangent(0)
for j in range(1,129):
    tt=intro_tangent(j/128)
    axis=prev_t.cross(tt)
    xx=intro_axes[-1]
    if axis.length>1e-10:
        xx=rotate_vec(xx,axis.normalized(),math.acos(max(-1,min(1,prev_t.dot(tt)))))
    xx=(xx-tt*xx.dot(tt)).normalized()
    intro_axes.append(xx)
    prev_t=tt
target_x=coil_frame(0).x_dir
end_t=intro_tangent(1)
end_x=intro_axes[-1]
roll=math.atan2(end_t.dot(end_x.cross(target_x)),end_x.dot(target_x))
def intro_frame(t):
    jj=min(127,int(t*128))
    f=t*128-jj
    xx=intro_axes[jj]*(1-f)+intro_axes[jj+1]*f
    tt=intro_tangent(t)
    xx=(xx-tt*xx.dot(tt)).normalized()
    xx=rotate_vec(xx,tt,roll*t*t*(3-2*t))
    return Plane(origin=intro_point(t),x_dir=xx,z_dir=tt)
def point(u):
    if u<intro_fraction:
        return intro_point(u/intro_fraction)
    return coil_point((u-intro_fraction)/(1-intro_fraction))
def frame(u):
    if u<intro_fraction:
        return intro_frame(u/intro_fraction)
    return coil_frame((u-intro_fraction)/(1-intro_fraction))
samples=[point(i/3000) for i in range(3001)]
arc=[0.]
for i in range(3000):
    arc.append(arc[-1]+(samples[i+1]-samples[i]).length)
def at_length(s):
    import bisect
    j=min(3000,max(1,bisect.bisect_left(arc,s)))
    return (j-1+(s-arc[j-1])/(arc[j]-arc[j-1]))/3000
bounds=[at_length(arc[-1]*i/count) for i in range(count+1)]
def tube(a,b,w,h,thick,closed=False):
    us=[a+(b-a)*j/24 for j in range(25)]
    out=loft([frame(u)*RectangleRounded(w,h,edge_r) for u in us])
    inside=loft([frame(u)*RectangleRounded(w-2*thick,h-2*thick,.3) for u in us])
    return (out-inside).fix()


from portcut import port_cut
from screwjoint import make_screw_joint_v1
base_wall=param("base_wall",3)
button_y=-39*scale
lid_t=param("plug_lid_thickness_mm",2)
closure_x=46*scale
flange_gap=param("usb_flange_clearance",.3)
switch_slot_l=param("switch_slot_length",5.9)
switch_slot_w=param("switch_slot_width",3.4)
switch_dz=base_h-24
usb_z=base_h/2
usb_face_y=base_d/2-3
usb_track_y=usb_face_y-.8
body=Cylinder(base_d/2,base_h,align=(Align.CENTER,Align.CENTER,Align.MIN))
body=fillet(body.edges().sort_by(Axis.Z)[-1:],1.5*scale)
body=body-Pos(0,0,(base_h-base_wall)/2)*Cylinder(base_d/2-base_wall,base_h-base_wall)
body=body-port_cut("usb_c",at=(0,base_d/2,usb_z),facing="+Y",depth=7,clearance=.25,recess=3)
outer_limit=Cylinder(base_d/2,base_h,align=(Align.CENTER,Align.CENTER,Align.MIN))
rail_bottom=usb_z-4.2
for x in [-11.2,11.2]:
    rail=Pos(x,usb_track_y+.1,(rail_bottom+base_h-base_wall)/2)*Box(4,5.8,base_h-base_wall-rail_bottom)
    body=body+(rail & outer_limit)
track_height=usb_z+3.36+flange_gap
body=body-Pos(0,usb_track_y,track_height/2)*Box(20+2*flange_gap,1.6+2*flange_gap,track_height)
body=body+Pos(0,button_y,17.4+switch_dz)*Box(12.4,7.5,7.2)
body=body-Pos(0,button_y,16.65+switch_dz)*Box(9.2,4.3,7.7)
body=body-Pos(0,button_y,21.3+switch_dz)*Box(10.8,6.8,1.4)
body=body-Pos(0,button_y,20.3+switch_dz)*extrude(RectangleRounded(switch_slot_l,switch_slot_w,.7),4.7)
body=body-extrude(RectangleRounded(stem_d+.6,stem_d+.6,.9),base_h+1)
lid_proxy=Cylinder(base_d/2-base_wall-.3,lid_t,align=(Align.CENTER,Align.CENTER,Align.MIN))
closure_through=[]
closure_hardware=[]
for j,x in enumerate([-closure_x,closure_x]):
    joint=make_screw_joint_v1(size="M2.5",at=Location((x,0,0),(180,0,0)),
        through=[(lid_proxy,lid_t)],seat="countersink",engage_depth=5.5,
        into=body,strategy="self_forming",material="PETG",finish="stainless",
        print_axis="vertical",mouth_facing="up",label="base closure")
    body=(body+joint.bosses-joint.engage_cuts).fix()
    closure_through.append(joint.through_cuts[0])
    closure_hardware.append(joint.hardware)
    print("Closure screw",j+1,joint.screw_length_mm,joint.bom)
body=body.fix()
body.color=srgb("#b41f32")
publish("base",body,"30cm插电版圆盘底座",material="petg",process="fdm",print_up="-z")
for j,screw in enumerate(closure_hardware):
    publish("base_screw_"+str(j+1),screw,"底盖螺钉 M2.5",role="fastener",material="stainless_steel")
print("Scaled base",base_d,base_h,"Path",arc[-1])