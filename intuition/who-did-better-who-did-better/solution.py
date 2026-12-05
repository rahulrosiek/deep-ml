def standout(score, class_scores):
    gemiddelde = sum(class_scores) / len(class_scores)
    som = 0
    for i in class_scores:
        som += (i-gemiddelde)**2
    gap = (som/len(class_scores)) ** 0.5

    return (score - gemiddelde) / gap
