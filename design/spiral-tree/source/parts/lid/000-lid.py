b=part("base")
driver_bottom=param("usb_driver_bottom_z",3)
driver_w=param("usb_driver_width",16)
driver_l=param("usb_driver_length",45)
driver_h=param("usb_driver_height",8.5)
gap=param("driver_fit_gap",.6)
wall=param("driver_cradle_wall",1.2)
body=Cylinder(b.base_d/2-b.base_wall-.3,b.lid_t,align=(Align.CENTER,Align.CENTER,Align.MIN))
body=body+Pos(0,0,b.lid_t)*extrude(Circle(b.base_d/2-b.base_wall-.3)-Circle(b.base_d/2-b.base_wall-2.3),2.4)
for cut in b.closure_through:
    body=body-cut
ow=driver_w+2*gap+2*wall
ol=driver_l+2*gap+2*wall
cradle=Pos(0,0,b.lid_t)*extrude(RectangleRounded(ow,ol,2)-RectangleRounded(driver_w+2*gap,driver_l+2*gap,.8),5)
for y in [-ol/2,ol/2]:
    cradle=cradle-Pos(0,y,b.lid_t+3)*Box(8,5,7)
body=body+cradle
for x in [-5,5]:
    body=body+Pos(x,0,b.lid_t)*Box(3,35,driver_bottom-b.lid_t,align=(Align.CENTER,Align.CENTER,Align.MIN))
for y in [-10,10]:
    for x in [-11.5,11.5]:
        body=body-Pos(x,y,b.lid_t/2)*Box(1.8,4,b.lid_t+1)
    body=body-Pos(0,y,.3)*Box(25,4,.6)
switch_bottom=b.base_h-7
for x in [-3.9,3.9]:
    body=body+Pos(x,b.button_y,b.lid_t)*Box(1,4.3,switch_bottom-b.lid_t,align=(Align.CENTER,Align.CENTER,Align.MIN))
capture_top=(b.base_h/2)-3.36-.3
for x in [-8.8,8.8]:
    body=body+Pos(x,(b.base_d/2-3.8)-1,b.lid_t/2)*Box(1.8,3.8,b.lid_t)
    body=body+Pos(x,(b.base_d/2-3.8),b.lid_t)*Box(1.8,1.8,capture_top-b.lid_t,align=(Align.CENTER,Align.CENTER,Align.MIN))
for x in [-b.closure_x,b.closure_x]:
    body=body-Pos(x,0,b.lid_t+1.2)*Box(8,8,2.6)
body=body.fix()
assert len(body.solids())==1
body.color=srgb("#b41f32")
publish("lid",body,"插电版底盖及灯串驱动托槽",material="petg",process="fdm",print_up="+z")
