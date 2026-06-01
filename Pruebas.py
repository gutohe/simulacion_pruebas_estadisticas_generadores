from collections import Counter
def prueba_promedios(nums, alpha=0.05):
    n = len(nums)
    media = sum(nums) / n

    z = (media - 0.5) * (12*n)**0.5

    zcrit = 1.96

    return abs(z) < zcrit

def prueba_frecuencias(nums, k=10, alpha=0.05):
    n = len(nums)
    intervalos = [0] * k

    for x in nums:
        idx = int(x * k)
        if idx == k: idx = k-1
        intervalos[idx] += 1

    esp = n / k
    chi = sum((obs - esp)**2 / esp for obs in intervalos)

    chi_criticos = {9: 16.92}  
    return chi < chi_criticos[k-1]


def prueba_series(nums, k=5, alpha=0.05):
    n = len(nums) - 1
    matriz = [[0]*k for _ in range(k)]

    for i in range(n):
        x = int(nums[i] * k)
        y = int(nums[i+1] * k)
        if x == k: x = k-1
        if y == k: y = k-1
        matriz[x][y] += 1

    esp = n / (k*k)
    chi = 0
    for i in range(k):
        for j in range(k):
            chi += (matriz[i][j] - esp)**2 / esp

    chi_crit = 36.42
    return chi < chi_crit


def prueba_ks(nums):
    nums_ordenados = sorted(nums)
    n = len(nums)

    d_plus = max((i+1)/n - nums_ordenados[i] for i in range(n))
    d_minus = max(nums_ordenados[i] - i/n for i in range(n))
    d = max(d_plus, d_minus)

    d_crit = 1.36 / (n**0.5)

    return d < d_crit


def categoria_poker(num_str):
    c = Counter(num_str)
    frecs = sorted(c.values(), reverse=True)

    if frecs == [5]: return "quintilla"
    if frecs == [4,1]: return "poker"
    if frecs == [3,2]: return "full"
    if frecs == [3,1,1]: return "terna"
    if frecs == [2,2,1]: return "dos_pares"
    if frecs == [2,1,1,1]: return "par"
    return "todos_diferentes"

def prueba_poker(nums, alpha=0.05):
    categorias = [categoria_poker(f"{int(x*100000):05d}") for x in nums]
    obs = Counter(categorias)

    probs = {
        "todos_diferentes": 0.3024,
        "par": 0.5040,
        "dos_pares": 0.1080,
        "terna": 0.0720,
        "full": 0.0090,
        "poker": 0.0045,
        "quintilla": 0.0001
    }

    n = len(nums)
    chi = sum((obs[c] - n*probs[c])**2 / (n*probs[c]) for c in probs)

    chi_crit = 12.59

    return chi < chi_crit

