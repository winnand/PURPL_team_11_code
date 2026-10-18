# PURPL Chamber Temperature Calculator
# Calculates a graph of chamber temperature vs. mixture ratio for a 
# given propellant combination and chamber pressure
from rocketcea.cea_obj import CEA_Obj
import numpy as np
import matplotlib.pyplot as plt

rankineToKelvin = 5/9

def chamber_temp_calc(ox_name, fuel_name, chamber_pressure, mixture_ratio):
    cea = CEA_Obj(oxName = ox_name, fuelName = fuel_name)
    return cea.get_Tcomb(chamber_pressure, mixture_ratio) * rankineToKelvin
    
def main():
    ox_name = "GOX"
    fuel_name = "Ethanol"
    chamber_pressure = 100 # psi
    
    mixture_ratio = 0.0
    chamber_temp = []
    mixture_ratios = []
    
    while mixture_ratio <= 20.0:
        mixture_ratios.append(mixture_ratio)
        #temp in kelvin
        chamber_temp.append(chamber_temp_calc(ox_name, fuel_name, chamber_pressure, mixture_ratio))
        mixture_ratio += 0.1
    
    plt.plot(mixture_ratios, chamber_temp)
    plt.title("Chamber Temperature vs. Mixture Ratio")
    plt.xlabel("Mixture Ratio (O/F)")
    plt.ylabel("Chamber Temperature (K)")
    plt.grid()
    plt.show()
    
if __name__ == "__main__":
    main()
        