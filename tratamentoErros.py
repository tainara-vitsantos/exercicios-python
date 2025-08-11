

def soma(a, b):
    try:
        return a + b
    except TypeError:
        return "Devem ser números"

print(soma(10, 5))        
print(soma(10, "cinco"))   
