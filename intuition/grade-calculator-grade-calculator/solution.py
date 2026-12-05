def final_grade(scores, weights):
    final_grade = 0
    som = sum(weights)
    for i in range(len(scores)):
        final_grade += scores[i]*(weights[i]/som)
    return final_grade