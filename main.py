from calculations import Cf_calc, OF_ratios_calc, compressible_area_calc, critical_ratio_calc, incompressible_area_calc, isp_calc, mass_flow_calc, throat_size, c_star_calc
import inputs
import calculations.constants as const



def main():
    OF_ratios = OF_ratios_calc.main([inputs.chosen_oxidizer], [inputs.chosen_fuel], inputs.chosen_chamber_pressure, inputs.desired_chamber_temperature, inputs.show_plots)
    print(OF_ratios)
    # Narrow the propellant combos down to the first one for the full calculations.
    OF_ratio = OF_ratios[0]
    
    cstar = c_star_calc.main(inputs.chosen_oxidizer, inputs.chosen_fuel, inputs.chosen_chamber_pressure, OF_ratio)
    
    #isp = isp_calc.main(inputs.chosen_oxidizer, inputs.chosen_fuel,
    #                       inputs.chosen_chamber_pressure, const.ambient_pressure, OF_ratio, const.nozzle_expansion)
    Cf = Cf_calc.main(inputs.chosen_oxidizer, inputs.chosen_fuel, 
                      inputs.chosen_chamber_pressure, const.ambient_pressure, OF_ratio, const.nozzle_expansion)
    isp = cstar * Cf / const.G
    exit_velocity = const.G * isp * inputs.mix_efficiency
    #in/s
    mass_flow = mass_flow_calc.main(inputs.thrust, exit_velocity)
    #lb/s
    throat_diameter = throat_size.main(mass_flow, cstar, inputs.chosen_chamber_pressure)
    #inches
    
    ox_mass_flow_rate = mass_flow * OF_ratio / (1 + OF_ratio)
    fuel_mass_flow_rate = mass_flow - ox_mass_flow_rate
    
    ox_critical_pressure = critical_ratio_calc.main(inputs.chosen_chamber_pressure, inputs.ox_specific_heat_ratio)
    if(ox_critical_pressure >= inputs.ox_upstream_pressure):
        print("ERROR: Oxidizer flow is not choked")
        return
    ox_area = compressible_area_calc.main(ox_mass_flow_rate, inputs.ox_upstream_pressure)
    fuel_area = incompressible_area_calc.main(fuel_mass_flow_rate, inputs.fuel_upstream_pressure, inputs.chosen_chamber_pressure)
    print("OF Ratio: ", OF_ratio)
    print("C* (in/s): ", cstar)
    print("ISP (s): ", isp)
    print("Exit velocity (in/s): ", exit_velocity)
    print("Mass Flow Rate (lbm/s): ", mass_flow)
    print("Throat Diameter (in): ", throat_diameter)
    print("Oxidizer Mass Flow Rate (lbm/s): ", ox_mass_flow_rate)
    print("Fuel Mass Flow Rate (lbm/s): ", fuel_mass_flow_rate)
    print("Critical Pressure (psia): ", ox_critical_pressure)
    print("Ox Flow Area (in^2): ", ox_area)
    print("Fuel Flow Area (in^2): ", fuel_area)


if __name__ == "__main__":
    main()
    