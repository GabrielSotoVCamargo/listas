class Bicicleta:
    def __init__(self, cor, modelo, ano, valor):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor

    def buzinar(self):
        print("Plim plim!")

    def parar(self):
        print("A bicicleta parou.")

    def correr(self):
        print("A bicicleta está correndo.")

b1 = Bicicleta("vermelha", "mountain bike", 2022, 1500)
b1.buzinar()
b1.parar()
b1.correr()
print(b1.cor, b1.modelo, b1.ano, b1.valor)

