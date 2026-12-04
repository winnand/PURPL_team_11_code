
#fuel_mass_flow_rate = 0.009809251117380529 #lbm/s. Calculated from RocketCEA code, Fuel mass flow only
fuel_mass_flow_rate = 0.004449401462257783 #kg/s. Converted from above
#pressure_drop = 70 #psi. Calculated from input parameters
fuel_pressure_drop = 482633 #pa. Converted from above
spray_angle = 50 #degrees. Chosen value, range from 45-60 deg
# https://drive.google.com/file/d/1Gz8Rwt2y9imfxBEwWAdL5GUjEK0NMZr-/view?usp=drive_link
mass_flow_coefficient = 0.3759 #unitless. Determined from above link
fuel_geometric_characteristic = 1.3133 #unitless. Determined from above link
#fuel_density = 0.02923 # lbm/in^3
fuel_density = 810 # kg/m^3. Converted from above
fuel_kinematic_viscosity = 0.00000175 #m^2/s. 
inlet_count = 1 #unitless. Chosen value, range from 1-4
inlet_radial_location_ratio = 0.4286758859 #unitless. Chosen to match vortex chamber and nozzle diameters
inlet_passage_length_ratio = 3 #unitless. Chosen value, range from 3-6
nozzle_length_ratio = 3 #unitless. Chosen value, range from 0.5-2
vortex_chamber_length_ratio = 2 #unitless. Chosen value, must be less than 2

#chamber_pressure = 150 + 14.7 #psi
#ox_mass_flow_rate = 0.007894734241677422 #lbm/s
ox_mass_flow_rate = 0.00449398464324233 #kg/s
chamber_pressure = 1135566.53 / 1000000 #MPa, converted from above
ox_nozzle_expansion_ratio = 1.15 #unitless, range from 1.05 to 1.25
ox_manifold_pressure = chamber_pressure * ox_nozzle_expansion_ratio
ox_geometric_characteristic = 1.5 #unitless, range from 0.4 to 3
ox_degree_of_nozzle_opening = 0.6666666666666666 #unitless. Chosen to match vortex chamber and nozzle diameters
ox_mass_flow_coefficient = 0.22 #textbook value
ox_temp = 298.15 # K
ox_inlet_count = 4

meters_to_inches = 39.3701 #conversion factor from meters to inches
gas_constant = 259.8 # what the fuck does this mean
polyentropic_exponent = 1.4 # what the fuck fuck does this mean
