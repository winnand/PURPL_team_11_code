# PURPL Throat Size Calculator
# Calculates throat size from fuel oxidizer mass flow, chamber pressure, and thrust, mix_efficieny
# mdot = F/v
# v = Isp * g
import numpy as np
import calculations.constants as const


def throat_size_calc(mass_flow, cstar, chamber_pressure):
    throat_area = (mass_flow*cstar)/(chamber_pressure)
    throat_diameter = 2 * np.sqrt(throat_area/np.pi)
    print("Throat Area: ", throat_area, " sq.in")
    return throat_diameter # inches
    
    
def main(mass_flow, cstar, chamber_pressure):
    diameter = throat_size_calc(mass_flow, cstar, chamber_pressure)
    if(diameter > (const.max_throat_diameter)):
        print("Note: Throat Diameter cannot exceed ", const.max_throat_diameter, " in")
        return None
    else:
        return diameter

