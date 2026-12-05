def spread(values):
    gemiddelde = sum(values) / len(values)

    spread = 0
    for i in values:
        spread += (i - gemiddelde)**2

    return (spread / len(values))**0.5