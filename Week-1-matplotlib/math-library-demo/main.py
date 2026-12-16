import math

oa = ob = 12

o_ang = 75

oc = od = 8

o_ang_r = math.radians(o_ang)

triangle_area = math.pow(oa, 2) * math.sin(o_ang_r) * 0.5

sector_area = math.pow(oc, 2) * math.pi * (o_ang/360)

print(triangle_area - sector_area)

arc_length = 2 * oc * math.pi * (o_ang/360)

ab = math.pow(oa, 2) * 2 - 2 * oa * ob * math.cos(o_ang_r)

ab = math.sqrt(ab)

print(arc_length)

print(ab + arc_length + 2*(oa - oc))