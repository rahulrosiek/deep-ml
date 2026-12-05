def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    aantal_legs = len(speeds)
    product = 1
    for i in speeds:
        product *= i
    som = 0
    for j in speeds:
        som += product / j

    return aantal_legs * product / som
