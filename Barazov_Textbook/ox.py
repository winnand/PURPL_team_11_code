import math
import inputs


phi = inputs.ox_nozzle_expansion_ratio * math.sqrt((inputs.polyentropic_exponent / (inputs.polyentropic_exponent-1)) * ((1 / (math.pow(inputs.ox_nozzle_expansion_ratio, 2/inputs.polyentropic_exponent)) -(1 / math.pow(inputs.ox_nozzle_expansion_ratio, (inputs.polyentropic_exponent + 1) / inputs.polyentropic_exponent)))))
nozzle_diameter = 0.948 * math.sqrt(inputs.ox_mass_flow_rate * math.sqrt(inputs.gas_constant * inputs.ox_temp) / (inputs.ox_mass_flow_coefficient * inputs.chamber_pressure * phi))/1000
inlet_radial_position = inputs.ox_degree_of_nozzle_opening * nozzle_diameter / 2
inlet_diameter = nozzle_diameter * math.sqrt(
    inputs.ox_degree_of_nozzle_opening / (inputs.ox_geometric_characteristic * inputs.ox_inlet_count)
)
vortex_chamber_diameter = 2 * inlet_radial_position + inlet_diameter

nozzle_diameter_output = nozzle_diameter * inputs.meters_to_inches
inlet_diameter_output = inlet_diameter * inputs.meters_to_inches
inlet_radial_position_output = inlet_radial_position * inputs.meters_to_inches
vortex_chamber_diameter_output = vortex_chamber_diameter * inputs.meters_to_inches

print("Nozzle Diameter: {:.10f} inches".format(nozzle_diameter_output))
print("Inlet Diameter: {:.10f} inches".format(inlet_diameter_output))
print("Inlet Radial Position: {:.10f} inches".format(inlet_radial_position_output))
print("Vortex Chamber Diameter: {:.10f} inches".format(vortex_chamber_diameter_output))