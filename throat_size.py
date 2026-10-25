# PURPL Throat Size Calculator
# Calculates throat size from fuel oxidizer mass flow, chamber pressure, and thrust, mix_efficieny
# mdot = F/v
# v = Isp * g
from rocketcea.cea_obj import CEA_Obj
import numpy as np



feetToMeters = 0.3048
psiToPa = 6894.76 # conversion factor from psi to Pascals
seaLevelPressure = 14.7 # psi, sea level standard atmospheric pressure
metersToFeet = 3.28084

def throat_size_calc(mass_flow, chamber_pressure, thrust, ox_name, fuel_name, mix_efficiency): 
    cea = CEA_Obj(oxName = ox_name, fuelName = fuel_name)
    cstar = cea.get_Cstar(Pc = chamber_pressure, MR = mass_flow) * feetToMeters #m/s
    
    coefficient_of_thrust = cea.get_PambCf(Pamb = seaLevelPressure, Pc = chamber_pressure, MR = mass_flow, eps=1)[0]
    isp = cstar * coefficient_of_thrust
    print("Cstar (m/s): ", cstar)
    print("Isp (m/s): ", isp)
    
    exhaust_velocity = isp * mix_efficiency
    print("Exhaust velocity (m/s): ", exhaust_velocity)
    
    mdot = thrust / exhaust_velocity
    
    throat_area = mdot*cstar/(chamber_pressure * psiToPa)
    print("Throat Area (m^2): ", throat_area)
    throat_diameter = 2*np.sqrt(throat_area/np.pi) / feetToMeters * 12
    return throat_diameter
    
    
def main():
    diameter = throat_size_calc(7, 150, 10, "GOX", "Ethanol", 0.8)
    if(diameter > (2/12)):
        print("Note: Throat Diameter cannot exceed 2 in")
        print("Throat Diameter (ft): ", diameter)
    else:
        print("Throat Diameter (ft): ", diameter)

if __name__ == "__main__":
    main()

