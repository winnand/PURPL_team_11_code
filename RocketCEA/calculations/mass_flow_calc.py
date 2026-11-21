import RocketCEA.calculations.constants as const

def main(thrust, exit_velocity):
    #https://docs.google.com/presentation/d/1Ir3itOIg2JzFPpJ6hirfUOrfENZwyur_G1xw1G6PSdw/edit?slide=id.g3717ae076ed_0_0#slide=id.g3717ae076ed_0_0
    """_summary_

    Args:
        thrust (_float_): Thrust of the rocket in pounds-force (lbf)
        exit_velocity (_float_): Exit velocity of the rocket exhaust in inches per second (in/s)

    Returns:
        _type_: _float_, Mass flow rate of the propellant in pound-mass per second (lbm/s)
    """
    # Exit velocity is in inches per second (in/s)
    # Thrust is in pounds-force (lbf)
    # G is the customary-unit conversion factor gc, with units lbm*in/(lbf*s^2).
    # Multiplying thrust by G and dividing by velocity gives mass flow in lbm/s.
    mass = thrust * const.G
    # mass is in poundals whatever the fuck that is
    mass_flow = mass / exit_velocity
    return mass_flow #lbm/s