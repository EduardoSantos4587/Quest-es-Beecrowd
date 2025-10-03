di = float(input())
n100 = di //100
dr = di % 100
n50 = dr // 50
dr = dr % 50 
n20 = dr // 20
dr = dr % 20 
n10 = dr // 10
dr = dr % 10 
n5 = dr // 5
dr = dr % 5
n2 = dr // 2
dr = dr % 2
m1 = dr // 1
dr = dr % 1
m50 = dr // 0.50
dr = dr % 0.50
m25 = dr // 0.25
dr = dr % 0.25
m10 = dr // 0.10
dr = dr % 0.10
m05 = dr // 0.05
dr = dr % 0.05
m01 = dr // 0.01


print(f"NOTAS:\n{n100:.0f} nota(s) de R$ 100.00\n{n50:.0f} nota(s) de R$ 50.00\n{n20:.0f} nota(s) de R$ 20.00\n{n10:.0f} nota(s) de R$ 10.00\n{n5:.0f} nota(s) de R$ 5.00\n{n2:.0f} nota(s) de R$ 2.00")
print(f"MOEDAS:\n{m1:.0f} moeda(s) de R$ 1.00\n{m50:.0f} moeda(s) de R$ 0.50\n{m25:.0f} moeda(s) de R$ 0.25\n{m10:.0f} moeda(s) de R$ 0.10\n{m05:.0f} moeda(s) de R$ 0.05\n{m01:.0f} moeda(s) de R$ 0.01")