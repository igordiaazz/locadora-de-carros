class Carro:
    def __init__(self, marca, modelo, ano, placa):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.placa = placa
        self._disponivel = True

    def alugar(self):
        if self._disponivel:
            self._disponivel = False
            print("Alugado com sucesso!")
        else:
            print(f"{self.marca} {self.modelo} já está alugado!")

    def devolver(self):
        if not self._disponivel:
            self._disponivel = True
            print("Devolvido com sucesso!")
        else:
            print(f"{self.marca} {self.modelo} ainda NÃO foi alugado!")

    def exibir(self):
        return f"{self.marca} | {self.modelo} | {self.ano} | {self.placa} | {self._disponivel}"
















