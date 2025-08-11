notas = []
for i in range(3):
    try:
        nota = float(input(f"Digite o {i+1}º número:"))
        notas.append(nota)
    except ValueError:
        print("Valor invalido. Por favor, digite um numero")
        break

if len(notas) == 3:
    media = sum(notas)/3
    print("media das notas:", media)
