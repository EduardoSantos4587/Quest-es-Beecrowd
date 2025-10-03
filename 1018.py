din = int(input())
din2 = din
n100=0
n50=0
n20=0
n10=0
n5=0
n2=0
n1=0


while (din>=100):
    din=din-100
    n100 = n100 + 1
    
while (din>=50):
    din=din-50
    n50 = n50 + 1
    
while (din>=20):
    din=din-20
    n20 = n20 + 1
    
while (din>=10):
    din=din-10
    n10 = n10 + 1
    
while (din>=5):
    din=din-5
    n5 = n5 + 1
    
while (din>=2):
    din=din-2
    n2 = n2 + 1
    
while (din>=1):
    din=din-1
    n1 = n1 + 1
    
print(din2)
print(n100,"nota(s) de R$ 100,00")
print(n50,"nota(s) de R$ 50,00")
print(n20,"nota(s) de R$ 20,00")
print(n10,"nota(s) de R$ 10,00")
print(n5,"nota(s) de R$ 5,00")
print(n2,"nota(s) de R$ 2,00")
print(n1,"nota(s) de R$ 1,00")