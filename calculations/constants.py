## The Unchangable Facts of the Project

## Specific to the Project
max_throat_diameter = 0.2 # inches
ambient_pressure = 14.7 # psi
nozzle_expansion = 1 # Ratio of nozzle exit area to throat area. 1 because we have no nozzle


## Measurement Conversion Factors
feetToInches = 12
inchesToFeet = 1 / feetToInches
rankineToKelvin = 5/9
newtons_to_lbf = 0.224809 # conversion factor from Newtons to pounds-force (lbf)
psigTopsia = ambient_pressure # add ambient pressure to convert psig to psia
G = 32.1740485564 * feetToInches # customary-unit conversion factor gc in lbm*in/(lbf*s^2)
poundForceToPoundMass = 32.1740485564


def kelvin_to_farenheit(kelvin):
    return kelvin * 9/5 - 459.67