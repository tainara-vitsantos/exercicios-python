def area_triangulo(largura,altura):
    return largura * altura / 2

largura = float(input("Digite a largura do triangulo:"))
altura = float(input("Digite a altura do triangulo:"))

area = area_triangulo(largura,altura)

print(f"Área do retângulo é {area}")