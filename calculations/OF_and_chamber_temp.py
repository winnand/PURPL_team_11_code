# PURPL Chamber Temperature Calculator
# Calculates a graph of chamber temperature vs. mixture ratio for a 
# given propellant combination and chamber pressure
from rocketcea.cea_obj import CEA_Obj
import numpy as np
import matplotlib.pyplot as plt
import calculations.constants as const

def chamber_temp_calc(ox_name, fuel_name, chamber_pressure, mixture_ratio):
    cea = CEA_Obj(oxName = ox_name, fuelName = fuel_name)
    return const.kelvin_to_farenheit(cea.get_Tcomb(chamber_pressure, mixture_ratio) * const.rankineToKelvin)
    
def main(ox_list, fuel_list, chamber_pressure, desired_chamber_temperature, show_plots):
    """_summary_

    args:
        ox_list (list[str]): a list of the oxidizers to be considered
        fuel_list (list[str]): a list of the fuels to be considered
        chamber_pressure (float): The chamber pressure in psig.
        desired_chamber_temperature (float): The desired chamber temperature in Kelvin.
        show_plots (bool): Whether to display the plots.
    returns:
        A plot of chamber temperature vs. mixture ratio for each propellant combination.
        OF_ratios (list[float]): The OF Ratios of the desired temperature (error if not acheiveable)
    """
    desired_chamber_temperature = const.kelvin_to_farenheit(desired_chamber_temperature)
    OF_ratios = []
    # Generate a range of mixture ratios to evaluate
    mixture_ratios = np.linspace(0, 8, 500)
    
    fig, ax = plt.subplots(len(ox_list), len(fuel_list), squeeze = False,)
    for i, ox in enumerate(ox_list):
        for n, fuel in enumerate(fuel_list):
            chamber_temp = []

            for mixture_ratio in mixture_ratios:
                #temp in kelvin
                chamber_temp.append(chamber_temp_calc(ox, fuel, chamber_pressure, mixture_ratio))

            ax[i, n].plot(mixture_ratios, chamber_temp)
            ax[i, n].set_title(f"{ox} and {fuel}")
            
            
            if desired_chamber_temperature > max(chamber_temp):
                print("Error: Desired chamber temperature is not achievable with the given propellant combination.")
                return None
                
            for mixture_ratio, temp in zip(mixture_ratios, chamber_temp):
                if temp >= desired_chamber_temperature:
                    OF_ratios.append(mixture_ratio)
                    break      
            
    fig.suptitle("Chamber Temperature vs. Mixture Ratio")
    fig.supxlabel("Mixture Ratio (O/F)")
    fig.supylabel("Chamber Temperature (°F)")
    if show_plots:
        plt.show()
    return OF_ratios
    

        