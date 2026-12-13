from carro import Carro

class Locadora:
    def __init__(self):
        self.carros = []

    def adicionar(self, carro):
        for c in self.carros:
            if c.placa == carro.placa:
                print("ATENÇÃO: Placas duplicadas!")
                return

        self.carros.append(carro)

    def listar_carros(self):
        print("---CARROS---")
        if len(self.carros) == 0:
            print("Lista vazia!")

        contador = 0
        for c in self.carros:
            contador += 1
            print(f"{contador}. {c.marca} {c.modelo} | {c.ano}")

    def buscar(self, placa):

        if not self.carros:
            print("Lista vazia")
            return

        for c in self.carros:
            if c.placa == placa:
                print(f"{c.marca} | {c.modelo} | {c.ano} | {c.placa}")
                return

        print("Placa inexistente!")


    def alugar_carro(self, placa):

        for c in self.carros:
            if c.placa == placa:
                c.alugar()
                return
        print("Placa inexistente!")


    def devolver_carro(self, placa):
        for c in self.carros:
            if c.placa == placa:
                c.devolver()
                return
        print("Placa inexistente!")


