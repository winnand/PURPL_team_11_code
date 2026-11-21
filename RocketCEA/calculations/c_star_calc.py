from rocketcea.cea_obj import CEA_Obj
import RocketCEA.calculations.constants as const

def main(cea, combustion_pressure, mix_ratio):
    return cea.get_Cstar(Pc=combustion_pressure, MR=mix_ratio) * const.feetToInches # in/s