somaPares = 0
for i in range(5):
    numero = int(input(f"Digite o {i+1}º número:"))
    if numero % 2 == 0:
        somaPares += numero

print("A soma dos números pares é:", somaPares)
