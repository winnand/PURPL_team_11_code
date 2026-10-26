import calculations.constants as const
from math import pi, sqrt
import inputs
    
def main(mass_flow, upstream_pressure, downstream_pressure): 
    term = inputs.incompressible_flow_coefficient * sqrt(2 * inputs.fuel_density * (upstream_pressure - downstream_pressure))
    return mass_flow/term