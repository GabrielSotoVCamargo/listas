class cachorro:
    def __init__(self, nome, idade, acordado=True):
        self.nome = nome
        self.idade = idade
        self.acordado = acordado

    def latir(self):
        if self.acordado:
            print(f"{self.nome} está latindo!")
        else:
            print(f"{self.nome} está dormindo e não pode latir.")

    def __del__(self):
        print(f"{self.nome} foi deletado.")

c1 = cachorro("Rex", 3)
c1.latir()