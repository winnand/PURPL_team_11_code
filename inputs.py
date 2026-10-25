import calculations.constants as const
from rocketcea.cea_obj import CEA_Obj

thrust = 2.5 #lbf
chosen_fuel_purity = 0.95 # 95% Ethanol
chosen_oxidizer = "GOX"
chosen_chamber_pressure = 150 + const.psigTopsia # psia, int in psig
desired_chamber_temperature = 5000 # F
mix_efficiency = 0.8
show_plots = True

#chosen_fuel = "Ethanol" # Everclear
chosen_fuel = [
    ["Ethanol", chosen_fuel_purity],
    ['H2O', 1 - chosen_fuel_purity]
]

# https://rocketcea.readthedocs.io/en/latest/functions.html#rocketcea.cea_obj.CEA_Obj