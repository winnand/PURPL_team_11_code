#Uncompressable flow only
import RocketCEA.calculations.constants as const

def main(chamber_pressure, gamma):
    r_crit = ((gamma + 1)/2)**(gamma/(gamma-1))
    p_crit = r_crit * chamber_pressure
    return p_crit