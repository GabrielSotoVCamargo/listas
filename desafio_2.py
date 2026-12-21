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

#   def __str__(self):
#        return f"Bicicleta(cor={self.cor}, modelo={self.modelo}, ano={self.ano}, valor={self.valor})"
# Metodo antigo para imprimir o objeto, mas não é necessário, pois o Python já possui um método __str__ padrão que imprime o objeto de forma legível.
     
    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"
# Desse jeito o método __str__ imprime o nome da classe e os atributos do objeto de forma legível. 
# A explicação é que o método join() é usado para concatenar os elementos de uma lista em uma única string, separando-os por vírgulas. 
# Já o valor for chave, valor in self.__dict__.items() é usado para iterar sobre os atributos do objeto e criar uma lista de strings no formato chave=valor.


    
b1 = Bicicleta("vermelha", "mountain bike", 2022, 1500)
b1.buzinar()
b1.parar()
b1.correr()
print(b1.cor, b1.modelo, b1.ano, b1.valor)

b2 = Bicicleta("azul", "speed", 2023, 2500)
b2.buzinar()


