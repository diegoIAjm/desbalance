k = int(input())

#cofre de plata
plata = k * (k + 1) // 2

# cofre de oro

n = k // 2

oro = n * (n + 1) 

desbalance = abs (plata - oro)

print(desbalance)


