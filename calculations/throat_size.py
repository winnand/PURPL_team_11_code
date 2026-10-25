# PURPL Throat Size Calculator
# Calculates throat size from fuel oxidizer mass flow, chamber pressure, and thrust, mix_efficieny
# mdot = F/v
# v = Isp * g
from rocketcea.cea_obj import CEA_Obj
import numpy as np
import calculations.constants as const




def throat_size_calc(ox_name, fuel_name,mass_flow, chamber_pressure, thrust, mix_efficiency): 
    cea = CEA_Obj(oxName = ox_name, fuelName = fuel_name)
    cstar = cea.get_Cstar(Pc = chamber_pressure, MR = mass_flow) * const.feetToMeters #m/s
    
    coefficient_of_thrust = cea.get_PambCf(Pamb = const.seaLevelPressure, Pc = chamber_pressure, MR = mass_flow, eps=1)[0]
    isp = cstar * coefficient_of_thrust
    print("Cstar (m/s): ", cstar)
    print("Isp (m/s): ", isp)
    
    exhaust_velocity = isp * mix_efficiency
    print("Exhaust velocity (m/s): ", exhaust_velocity)
    
    mdot = thrust / exhaust_velocity
    
    throat_area = mdot*cstar/(chamber_pressure * const.psiToPascals)
    print("Throat Area (m^2): ", throat_area)
    throat_diameter = 2*np.sqrt(throat_area/np.pi) / const.feetToMeters * const.feetToInches # inches
    return throat_diameter # inches
    
    
def main(ox_name, fuel_name, mass_flow, chamber_pressure, thrust, mix_efficiency):
    diameter = throat_size_calc(ox_name, fuel_name, mass_flow, chamber_pressure, thrust, mix_efficiency)
    if(diameter > (const.max_throat_diameter)):
        print("Note: Throat Diameter cannot exceed ", const.max_throat_diameter, " in")
        return None
    else:
        return diameter

if __name__ == "__main__":
    main()

