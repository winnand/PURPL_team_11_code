from rocketcea.cea_obj import CEA_Obj
import calculations.constants as const

def main(cea, chamber_pressure, ambient_pressure, mix_ratio, nozzle_expansion):
    return cea.get_PambCf(Pamb=ambient_pressure, Pc=chamber_pressure, MR=mix_ratio, eps=nozzle_expansion)[0]