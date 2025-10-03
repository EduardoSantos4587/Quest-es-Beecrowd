
import math

num1 = str(input())
num2 = str(input())

numeros1 = num1.split()
numeros2 = num2.split()

numeros1 = [float(x) for x in numeros1]
numeros2 = [float(x) for x in numeros2]


x1, y1 = numeros1
x2, y2 = numeros2

numero=(x1-x2)**2 + (y1-y2)**2
raiz = math.sqrt(numero)
print(f"{raiz:.4f}")
