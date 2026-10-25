from calculations import OF_ratios_calc, isp_calc, mass_flow_calc, throat_size, c_star_calc
import inputs
import calculations.constants as const



def main():
    OF_ratios = OF_ratios_calc.main([inputs.chosen_oxidizer], [inputs.chosen_fuel], inputs.chosen_chamber_pressure, inputs.desired_chamber_temperature, inputs.show_plots)
    print(OF_ratios)
    # Narrow the propellant combos down to the first one for the full calculations.
    OF_ratio = OF_ratios[0]
    
    isp = isp_calc.main(inputs.chosen_oxidizer, inputs.chosen_fuel, inputs.chosen_chamber_pressure, const.ambient_pressure, OF_ratio, const.nozzle_expansion)
    cstar = c_star_calc.main(inputs.chosen_oxidizer, inputs.chosen_fuel, inputs.chosen_chamber_pressure, OF_ratio)
    exit_velocity = const.G * isp
    #ft/s
    mass_flow = mass_flow_calc.main(inputs.thrust, exit_velocity)
    #lb/s
    throat_diameter = throat_size.main(mass_flow, cstar, inputs.chosen_chamber_pressure)
    #inches
    
    ox_mass_flow_rate = mass_flow * OF_ratio / (1 + OF_ratio)
    fuel_mass_flow_rate = mass_flow - ox_mass_flow_rate
    
    
    print("OF Ratio: ", OF_ratio)
    print("Throat Diameter (in): ", throat_diameter)
    print("Oxidizer Mass Flow Rate (lb/s): ", ox_mass_flow_rate)
    print("Fuel Mass Flow Rate (lb/s): ", fuel_mass_flow_rate)


if __name__ == "__main__":
    main()
    