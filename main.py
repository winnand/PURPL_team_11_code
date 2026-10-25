from calculations import OF_ratios, isp_c_star, throat_size
import inputs



def main():
    OF_ratios = OF_ratios.main([inputs.chosen_oxidizer], [inputs.chosen_fuel], inputs.chosen_chamber_pressure, inputs.desired_chamber_temperature, inputs.show_plots)
    print(OF_ratios)
    # Narrow the propellant combos down to the first one for the full calculations.
    OF_ratio = OF_ratios[0]
    
    exit_velocity = isp_c_star.get_isp(inputs.chosen_oxidizer, inputs.chosen_fuel, inputs.chosen_chamber_pressure, inputs.Pamb, OF_ratio, inputs.nozzle_expansion)
    mass_flow = mass_flow.main(OF_ratio)
    throat_diameter = throat_size.main(inputs.chosen_oxidizer, inputs.chosen_fuel, 7, inputs.chosen_chamber_pressure, inputs.thrust, inputs.mix_efficiency) 
    #inches


if __name__ == "__main__":
    main()
    