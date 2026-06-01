from Pruebas import (
    prueba_promedios,
    prueba_frecuencias,
    prueba_series,
    prueba_ks,
    prueba_poker
)
xn = 61
a = 501
m = 250000
c = 29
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