from rocketcea.cea_obj import CEA_Obj
import calculations.constants as const

def main(ox, fuel, combustion_pressure, mix_ratio):
    cea = CEA_Obj(oxName = ox, fuelName = fuel)
    return cea.get_Cstar(Pc=combustion_pressure, MR=mix_ratio) * const.feetToInches # in/s