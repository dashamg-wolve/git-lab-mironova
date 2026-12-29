#вариант 14
from math import*

x, y = float(input()), float(input())
r = abs(sqrt(sin(y)**2 + 6.835) + e**x)
print(r)

y, h = float(input()), float(input())
p = (e**(y + 2.5) + 7.1 * (h**3)) / (log(sqrt(y + 0.04 * h)))
print(p)

b = int(input()) #6
k = 3.4
t = b**2 + k**3
a = sqrt(b + t)
y = sin(a**2 + b**2)**4
print(t, a, y)

x = 3.741
y = -0.825
z = 0.845
a = ((1+sinh(x+y)**2)/(abs(x-((2*y)/(1+x**2*y**2)))))*(x**(abs(y)))
b = cos(atan(1/z))**2
print(a, b)


