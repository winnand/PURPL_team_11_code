
import calculations.constants as const
from math import pi, sqrt
import inputs
    
def main(mass_flow, upstream_pressure):
    gamma = inputs.ox_specific_heat_ratio 
    term = gamma * inputs.ox_density * upstream_pressure * ((2 / (gamma + 1)) ** ((gamma + 1) / (gamma - 1)))
    area = (mass_flow / (inputs.compressible_flow_coefficient * sqrt(term)))
    return area