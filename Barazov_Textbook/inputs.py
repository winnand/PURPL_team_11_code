
#mass_flow_rate = 0.0060052932722515755 #lbm/s. Calculated from RocketCEA code, Fuel mass flow only
mass_flow_rate = 0.002723822 #kg/s. Converted from above
#pressure_drop = 250 #psi. Calculated from input parameters
pressure_drop = 1723690 #pa. Converted from above
spray_angle = 50 #degrees. Chosen value, range from 90-120 deg
# https://drive.google.com/file/d/1Gz8Rwt2y9imfxBEwWAdL5GUjEK0NMZr-/view?usp=drive_link
mass_flow_coefficient = 0.3759 #unitless. Determined from above link
geometric_characteristic = 1.3133 #unitless. Determined from above link
#fuel_density = 0.02923 # lbm/in^3
fuel_density = 810 # kg/m^3. Converted from above
fuel_kinematic_viscosity = 0.00000175 #m^2/s. 
inlet_count = 3 #unitless. Chosen value, range from 1-4
inlet_radial_location_ratio = 3 #unitless. Chosen value, range from 1-3. The location of the inlet relative to the center of the injector measured in terms of the inlet radius. A value of 1 means the inlet is located at a distance from the center equal to the inlet radius. A value of 2 means the inlet is located at a distance from the center equal to twice the inlet radius, and so on.
inlet_passage_length_ratio = 6 #unitless. Chosen value, range from 3-6
nozzle_length_ratio = 2 #unitless. Chosen value, range from 0.5-2
vortex_chamber_length_ratio = 2 #unitless. Chosen value, must be less than 2

meters_to_inches = 39.3701 #conversion factor from meters to inches
