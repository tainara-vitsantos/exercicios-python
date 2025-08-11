
def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Não é possivel dividir por 0"
    except TypeError:
        return "Os argumentos devem ser números"

print(dividir(10, 2))        
print(dividir(10, 0))
print(dividir(10, "dois"))      