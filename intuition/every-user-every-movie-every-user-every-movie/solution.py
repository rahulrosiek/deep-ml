def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    alls_like = []

    for i in movies:
        all_like = []

        for k in range(tastes.shape[1]):
            like = 0

            for j in range(len(i)):
                like += i[j] * tastes[j][k]

            all_like.append(like)

        alls_like.append(all_like)

    return (alls_like)