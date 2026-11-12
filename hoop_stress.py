import math

pressure = 400          # psi
yield_strength = 30000  # psi, stainless steel 304
inner_diameter = 1.45*2      # in
safety_factor = 2

a = inner_diameter / 2                      # inner radius
max_stress = yield_strength / safety_factor  # allowable stress, 15000 psi

b = a * math.sqrt((max_stress + pressure) / (max_stress - pressure))  # outer radius
t = b - a                                    # wall thickness

print("Outer radius:", b, "in")
print("Required wall thickness:", t, "in")
ratio = b/a
print("Ratio of outer to inner radius:", ratio)
if(ratio < 1.1):
    print("Warning: The ratio of outer to inner radius is less than 1.1, which means you have to use a thin wall formula.")