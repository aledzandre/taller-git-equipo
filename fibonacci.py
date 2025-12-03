
#José Martinez
##se hara la suma de cada numero con el anterior
def fibonacci(n):  #declarar variable n
    if n <= 0:
        return []
    serie = [0, 1]
    while len(serie) < n:  #se pone el mientras
        serie.append(serie[-1] + serie[-2])
    return serie[:n]  #se retorna n
