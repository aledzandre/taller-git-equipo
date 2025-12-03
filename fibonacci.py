
def fibonacci(n):
    if n <= 0:
        return []
    serie = [0, 1]
    while len(serie) < n:
        serie.append(serie[-1] + serie[-2])
    return serie[:n]
