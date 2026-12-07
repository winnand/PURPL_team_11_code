import math
import matplotlib.pyplot as plt
import numpy as np
from calculations import Cf_calc, OF_ratios_calc, c_star_calc, compressible_area_calc, critical_ratio_calc, incompressible_area_calc, isp_calc, mass_flow_calc
from calculations import throat_size
import inputs
import calculations.constants as const
from rocketcea.cea_obj import CEA_Obj, add_new_fuel


def main():
    add_new_fuel(inputs.fuel_name, inputs.card_str)
    cea = CEA_Obj(oxName = inputs.chosen_oxidizer, fuelName = inputs.fuel_name)
    OF_ratio = OF_ratios_calc.main(cea, inputs.chosen_chamber_pressure, inputs.desired_chamber_temperature, inputs.show_plots)
    
    cstar = c_star_calc.main(cea, inputs.chosen_chamber_pressure, OF_ratio)
    
    #isp = isp_calc.main(cea, inputs.chosen_chamber_pressure, const.ambient_pressure, OF_ratio, const.nozzle_expansion)
    Cf = Cf_calc.main(cea, inputs.chosen_chamber_pressure, const.ambient_pressure, OF_ratio, const.nozzle_expansion)
    isp = cstar * Cf / const.G

    mixture_ratios = np.linspace(0, 8, 500)
    isp_values = [
        cea.estimate_Ambient_Isp(
            Pc=inputs.chosen_chamber_pressure,
            MR=mixture_ratio,
            eps=const.nozzle_expansion,
            Pamb=const.ambient_pressure,
        )[0]
        for mixture_ratio in mixture_ratios
    ]
    fig, ax = plt.subplots()
    ax.plot(mixture_ratios, isp_values)
    ax.scatter(OF_ratio, isp, color="red", zorder=3,
               label=f"Selected O/F: {OF_ratio:.3f}")
    ax.set_title("Specific Impulse vs. Mixture Ratio")
    ax.set_xlabel("Mixture Ratio (O/F)")
    ax.set_ylabel("Specific Impulse (s)")
    ax.legend()
    if inputs.show_plots:
        plt.show()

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
    print("Total Ox Flow Area (in^2): ", ox_area)
    print("Total Fuel Flow Area (in^2): ", fuel_area)
    print("Total Ox Flow Diameter (in): ", 2 * math.sqrt((ox_area) / math.pi))
    print("Total Fuel Flow Diameter (in): ", 2 * math.sqrt((fuel_area) / math.pi))
    chamber_volume = inputs.lstar * (math.pi * (throat_diameter/2)**2)
    print("Chamber Volume (in^3): ", chamber_volume)


if __name__ == "__main__":
    main()
    