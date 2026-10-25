from calculations import OF_and_chamber_temp, throat_size
import inputs



def main():
    OF_ratios = OF_and_chamber_temp.main([inputs.chosen_oxidizer], [inputs.chosen_fuel], inputs.chosen_chamber_pressure, inputs.desired_chamber_temperature, inputs.show_plots)
    print(OF_ratios)
    throat_diameter = throat_size.main(inputs.chosen_oxidizer, inputs.chosen_fuel, 7, inputs.chosen_chamber_pressure, inputs.thrust, inputs.mix_efficiency) 
    #inches


if __name__ == "__main__":
    main()
    