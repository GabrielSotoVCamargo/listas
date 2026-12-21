class veiculo:
    def __init__(self, cor, numero_rodas, placa ):
        self.cor = cor
        self.numero_rodas = numero_rodas
        self.placa = placa

    def ligar(self):
        print("Ligando o veículo")

    def Numero_rodas(self):
        print("Número de rodas:", self.numero_rodas)
        return self.numero_rodas

    def __str__(self):
        return self.cor
        

 


class Motocicleta(veiculo):
    pass

class Carro(veiculo):
    pass

class Caminhao(veiculo):
    def __init__(self, cor, numero_rodas, placa, carregado):
        super().__init__(cor, numero_rodas, placa)
        self.carregado = carregado

    def carregar(self):
        if self.carregado:
            print("O caminhão está carregado.")
        else:
            print("O caminhão não está carregado.")
       



moto = Motocicleta("vermelha", 2, "ABC-1234")
moto.ligar()
moto.Numero_rodas()
print(moto)



carro = Carro("azul", 4, "XYZ-5678")
carro.ligar()  
carro.Numero_rodas()




caminhao = Caminhao("branca", 8, "DEF-9012", False)
caminhao.ligar()
caminhao.carregar()
caminhao.Numero_rodas()
