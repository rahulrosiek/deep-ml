def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    all_like = []
    count = 0
    for i in movies:
        like = 0
        for j in range(len(i)):
            like += taste[j] * movies[count][j]
        all_like.append(like)
        count+=1
    return all_like