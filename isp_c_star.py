from rocketcea.cea_obj import CEA_Obj
import numpy as np
import matplotlib.pyplot as plt

def get_isp(ox="GO2", fuel="LH2", combustion_pressure=120, Pamb=14.7, mix_ratio=0.8, nozzle_expansion=1):
    cea = CEA_Obj(oxName = ox, fuelName = fuel)
    return cea.estimate_Ambient_Isp(Pc=combustion_pressure, MR=mix_ratio, eps=nozzle_expansion, Pamb=Pamb)(0)

def get_cstar(ox="GO2", fuel="LH2", combustion_pressure=120, mix_ratio=0.8):
    cea = CEA_Obj(oxName = ox, fuelName = fuel)
    return cea.get_Cstar(Pc=combustion_pressure, MR=mix_ratio) # ft/s

def main():

if __name__ == "main":
    main()