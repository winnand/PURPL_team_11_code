import calculations.constants as const

thrust = 10 * const.newtons_to_lbf #lbf
chosen_fuel = "Ethanol" # Everclear
chosen_fuel_purity = 0.95 # 95% Ethanol
chosen_oxidizer = "GOX"
chosen_chamber_pressure = 150 # psig
desired_chamber_temperature = const.kelvin_to_farenheit(3000) # K
mix_efficiency = 0.8
show_plots = True

# https://rocketcea.readthedocs.io/en/latest/functions.html#rocketcea.cea_obj.CEA_Obj