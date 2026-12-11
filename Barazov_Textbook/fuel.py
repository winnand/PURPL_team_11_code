import math
import inputs
from scipy.optimize import brentq

mass_flow_coefficient = inputs.mass_flow_coefficient
spray_angle = inputs.spray_angle


#https://drive.google.com/file/d/1zv1zFL4fLteSBLGrlKLfrVfN8w39t6gd/view?usp=drive_link
nozzle_radius = 0.475 * math.sqrt(inputs.fuel_mass_flow_rate / (mass_flow_coefficient * math.sqrt(inputs.fuel_density * inputs.fuel_pressure_drop)))

i = 0
old_nozzle_radius = 0

while i < 100:
    old_nozzle_radius = nozzle_radius
    #https://drive.google.com/file/d/15Th4TMEgsqmTZWOGD1iDmgoQ83tjZbl2/view?usp=sharing
    inlet_radial_location = inputs.inlet_radial_location_ratio * nozzle_radius
    inlet_radius = math.sqrt((inlet_radial_location * nozzle_radius) / (inputs.inlet_count * inputs.fuel_geometric_characteristic))

    #https://drive.google.com/file/d/11-blV1ttqm3RqA0z6WsB5434S6_OeQyk/view?usp=sharing
    inlet_passage_length = inputs.inlet_passage_length_ratio * inlet_radius
    nozzle_length = inputs.nozzle_length_ratio * nozzle_radius
    vortex_chamber_length = inputs.vortex_chamber_length_ratio * inlet_radial_location
    vortex_chamber_radius = inlet_radial_location + inlet_radius

    reynolds_number = 0.637 * inputs.fuel_mass_flow_rate / (math.sqrt(inputs.inlet_count) * inlet_radius * inputs.fuel_density * inputs.fuel_kinematic_viscosity)
    friction_coefficient = 0.3164 / math.pow(reynolds_number, 0.25)


    geometric_characteristic_eq = (nozzle_radius * inlet_radial_location) / ((inputs.inlet_count * math.pow(inlet_radius, 2)) + (friction_coefficient/2) * (inlet_radial_location * max(inlet_radial_location - nozzle_radius, 0)))

    y = brentq(
            lambda y: geometric_characteristic_eq*y**3 + math.sqrt(2)*y**2 - math.sqrt(2),
            0, 1
        )
    mass_flow_coefficient = (y**3)/(math.sqrt(2 - y**2))
    spray_angle = math.degrees(math.atan(math.sqrt(2*(1-y**2)/y**2)))

    #https://drive.google.com/file/d/1yOhVh0NxxAWt3R3mSAr0X3ZYgclG165V/view?usp=sharing
    inlet_tilt_angle = 90 - math.degrees(math.atan(vortex_chamber_radius / inlet_passage_length))

    #https://drive.google.com/file/d/1DV_WpiIQ-giOQk0-kLa3ttc873fqC8wz/view?usp=sharing
    local_loss_coefficient = (-.4/60) * (inlet_tilt_angle - 30) + 0.9
    hydraulic_loss_coefficient = local_loss_coefficient + friction_coefficient * inlet_passage_length / (2*inlet_radius)

    #https://drive.google.com/file/d/1axMdm9BitNVYakO7I1zPogw5kv6RwfG6/view?usp=sharing
    mass_flow_coefficient = mass_flow_coefficient / math.sqrt(1 + hydraulic_loss_coefficient * math.pow(mass_flow_coefficient, 2) * math.pow(inputs.fuel_geometric_characteristic, 2) / math.pow(inputs.inlet_radial_location_ratio, 2))

    nozzle_radius = 0.475 * math.sqrt(inputs.fuel_mass_flow_rate / (mass_flow_coefficient * math.sqrt(inputs.fuel_density * inputs.fuel_pressure_drop)))

    geometric_characteristic_eq = (nozzle_radius * inlet_radius) / (inputs.inlet_count * math.pow(inlet_radius, 2)) 
    i = i + 1
    
    
# Unit conversions from meters to inches
nozzle_diameter_output = nozzle_radius * inputs.meters_to_inches * 2
nozzle_length_output = nozzle_length * inputs.meters_to_inches
inlet_diameter_output = inlet_radius * inputs.meters_to_inches * 2
inlet_passage_length_output = inlet_passage_length * inputs.meters_to_inches
nozzle_length_output = nozzle_length * inputs.meters_to_inches
vortex_chamber_length_output = vortex_chamber_length * inputs.meters_to_inches
vortex_chamber_diameter_output = vortex_chamber_radius * inputs.meters_to_inches * 2

# Print the results
print("Nozzle Diameter: {:.10f} inches".format(nozzle_diameter_output))
print("Nozzle Length: {:.10f} inches".format(nozzle_length_output))
print("Inlet Diameter: {:.10f} inches".format(inlet_diameter_output))
print("Inlet Passage Length: {:.10f} inches".format(inlet_passage_length_output))
print("Vortex Chamber Length: {:.10f} inches".format(vortex_chamber_length_output))
print("Vortex Chamber Diameter: {:.10f} inches".format(vortex_chamber_diameter_output))
print("Spray Angle: {:.10f} degrees".format(spray_angle))
print("Reynolds Number: {:.10f}".format(reynolds_number))
print("Inlet Tilt Angle: {:.10f}".format(inlet_tilt_angle))

speed = math.sqrt(2 * inputs.fuel_pressure_drop / inputs.fuel_density)
print("Speed: {:.10f} m/s".format(speed))