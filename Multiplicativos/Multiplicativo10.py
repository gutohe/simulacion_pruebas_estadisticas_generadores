from Pruebas import (
    prueba_promedios,
    prueba_frecuencias,
    prueba_series,
    prueba_ks,
    prueba_poker
)
xn = 21
a = 6
m = 199999
nums = []         
limite = m

for i in range(limite):
    xn = (a * xn) % m
    nums.append(xn / m) 

print("Promedios:", prueba_promedios(nums))
print("Frecuencias:", prueba_frecuencias(nums))
print("Series:", prueba_series(nums))
print("Kolmogorov:", prueba_ks(nums))
print("Poker:", prueba_poker(nums))