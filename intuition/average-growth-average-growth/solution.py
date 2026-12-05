def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    product = 1
    lenfactor= len(factors)
    for i in factors:
        product *= i
    return product ** (1/lenfactor)