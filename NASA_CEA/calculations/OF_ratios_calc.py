# PURPL OF Ratios Calculator
# Calculates a graph of chamber temperature vs. mixture ratio for a 
# given propellant combination and chamber pressure
from rocketcea.cea_obj import CEA_Obj
import numpy as np
import matplotlib.pyplot as plt
import calculations.constants as const

def chamber_temp_calc(cea, chamber_pressure, mixture_ratio):
    return const.kelvin_to_farenheit(cea.get_Tcomb(chamber_pressure, mixture_ratio) * const.rankineToKelvin)
    
def main(cea, chamber_pressure, desired_chamber_temperature, show_plots):
    """_summary_

    args:
        cea (CEA_Obj): A CEA object for the propellant combination
        chamber_pressure (float): The chamber pressure in psia.
        desired_chamber_temperature (float): The desired chamber temperature in Fahrenheit.
        show_plots (bool): Whether to display the plots.
        chamber_pressure (float): The chamber pressure in psia.
        desired_chamber_temperature (float): The desired chamber temperature in Fahrenheit.
        show_plots (bool): Whether to display the plots.
    returns:
        A plot of chamber temperature vs. mixture ratio for each propellant combination.
        OF_ratios (list[float]): The OF Ratios of the desired temperature (error if not acheiveable)
    """
    # Generate a range of mixture ratios to evaluate
    mixture_ratios = np.linspace(0, 8, 500)
    
    chamber_temp = []

    for mixture_ratio in mixture_ratios:
        #temp in F
        chamber_temp.append(chamber_temp_calc(cea, chamber_pressure, mixture_ratio))

    
    if desired_chamber_temperature > max(chamber_temp):
        print("Error: Desired chamber temperature is not achievable with the given propellant combination.")
        return None
        
        
    OF_ratio = 0
    selected_temp = chamber_temp[-1]
    for mixture_ratio, temp in zip(mixture_ratios, chamber_temp):
        if temp >= desired_chamber_temperature:
            OF_ratio = mixture_ratio
            selected_temp = temp
            break      
            
    fig, ax = plt.subplots()
    ax.plot(mixture_ratios, chamber_temp)
    ax.scatter(OF_ratio, selected_temp, color="red", zorder=3,
               label=f"Selected O/F: {OF_ratio:.3f}")
    ax.set_title("Chamber Temperature vs. Mixture Ratio")
    ax.set_xlabel("Mixture Ratio (O/F)")
    ax.set_ylabel("Chamber Temperature (°F)")
    ax.legend()
    if show_plots:
        plt.show()
    return OF_ratio
    

        