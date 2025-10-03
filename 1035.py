lista1 = input(). strip()
valores1 = lista1. split()
A , B, C ,D = valores1

if (B > C and A > D ):
    if((C + D) >(A + B)):
        if(C >0 and D >0 ):
            if((A%2)==0):
                print("Valores aceitos")
else:
    print("Valores nao aceitos")