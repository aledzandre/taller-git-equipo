
def numeros_perfectos(n):
    perfectos = []
    num = 2
    while len(perfectos) < n:
        suma_divisores = sum(i for i in range(1, num) if num % i == 0)
        if suma_divisores == num:
            perfectos.append(num)
        num += 1
    return perfectos
