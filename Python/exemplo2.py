def verificar_primo(numero):
    if numero < 2:
        return False
    for i in range(2,numero):
        if( numero % i == 0):
            return False
    return True
    
numero = int(input("Digite um numero:"))
    
if verificar_primo(numero):
    print(f"O numero {numero} é primo")
else:
    print(f"o numero {numero} não é primo")
            