import calculations.constants as const
from rocketcea.cea_obj import CEA_Obj

thrust = 2.5 #lbf
chosen_fuel_purity = 0.95 # 95% Ethanol
chosen_oxidizer = "GOX"
chosen_chamber_pressure = 150 + const.psigTopsia # psia, int in psig
desired_chamber_temperature = 5000 # F
mix_efficiency = 0.8
incompressible_flow_coefficient = 0.85
compressible_flow_coefficient = 0.85
ox_specific_heat_ratio = 1.4 # Gamma for the oxidizer (GOX)
# Estimated GOX density at 20 C and 400 psig (414.7 psia), including real-gas correction.
ox_density = 0.0013925 # lbm/in^3
ox_upstream_pressure = 400 + const.psigTopsia #psia, int in psig
# Estimated liquid ethanol density at 20 C and 400 psig (414.7 psia), including pressure correction.
fuel_density = 0.0285996 # lbm/in^3
fuel_upstream_pressure = 400 + const.psigTopsia# psia, int in psig
show_plots = False

chosen_fuel = "Ethanol" # Everclear
#chosen_fuel = [
#    ["Ethanol", chosen_fuel_purity],
#    ['H2O', 1 - chosen_fuel_purity]
#]

# https://rocketcea.readthedocs.io/en/latest/functions.html#rocketcea.cea_obj.CEA_Obj