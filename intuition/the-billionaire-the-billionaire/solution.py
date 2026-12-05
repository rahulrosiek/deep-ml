def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    sal = sorted(salaries)
    lengthsal = len(sal)
    i = len(salaries)//2
    if lengthsal % 2 == 1:
        return sal[i]
    return (sal[i] + sal[i-1])/2
    