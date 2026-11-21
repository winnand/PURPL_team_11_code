import RocketCEA.calculations.constants as const
from math import pi, sqrt
import RocketCEA.inputs as inputs
    
def main(mass_flow, upstream_pressure, downstream_pressure): 
    # G converts between pound-mass and pound-force units in the flow equation.
    term = inputs.incompressible_flow_coefficient * sqrt(
        2 * const.G * inputs.fuel_density * (upstream_pressure - downstream_pressure)
    )
    return mass_flow/term