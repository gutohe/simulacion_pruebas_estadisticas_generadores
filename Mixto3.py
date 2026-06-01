from Pruebas import (
    prueba_promedios,
    prueba_frecuencias,
    prueba_series,
    prueba_ks,
    prueba_poker
)

xn = 99991
a = 600001
m = 10**6
c = 1
nums = []         
limite = m

for i in range(limite):
    xn = (a * xn + c) % m
    nums.append(xn / m) 

print("Promedios:", prueba_promedios(nums))
print("Frecuencias:", prueba_frecuencias(nums))
print("Series:", prueba_series(nums))
print("Kolmogorov:", prueba_ks(nums))
print("Poker:", prueba_poker(nums))

