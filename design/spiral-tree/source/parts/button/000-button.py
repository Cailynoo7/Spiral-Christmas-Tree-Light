# cell: button

b=part("base")
cap_l=param("slider_cap_length",6)
cap_w=param("slider_cap_width",4)
cap_h=param("slider_cap_height",1.2)
flange=Pos(0,b.button_y,20.9+b.switch_dz)*extrude(RectangleRounded(8.4,6.0,.8),.8)
shaft=Pos(0,b.button_y,21.7+b.switch_dz)*extrude(RectangleRounded(3.5,2.6,.4),3.1)
head=Pos(0,b.button_y,24.8+b.switch_dz)*extrude(RectangleRounded(cap_l,cap_w,.8),cap_h)
body=flange+shaft+head
body=body-Pos(0,b.button_y,20.8+b.switch_dz)*Box(1.9,1.9,3.8,align=(Align.CENTER,Align.CENTER,Align.MIN))
body.color=srgb("#f0e7d9")
publish("button",body,"白色两档滑动开关帽",material="petg",process="fdm",print_up="+z")
