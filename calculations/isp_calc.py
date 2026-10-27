from rocketcea.cea_obj import CEA_Obj

def main(ox, fuel, combustion_pressure, Pamb, mix_ratio, nozzle_expansion):
    cea = CEA_Obj(oxName = ox, fuelName = fuel)
    return cea.estimate_Ambient_Isp(Pc=combustion_pressure, 
                                    MR=mix_ratio, 
                                    eps=nozzle_expansion, 
                                    Pamb=Pamb)[0] #s
