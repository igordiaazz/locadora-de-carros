from carro import Carro
from locadora import Locadora

locadora = Locadora()

while True:
    print("---IGOR'S CARS---")
    print("1. Adicionar carro")
    print("2. Listar carros")
    print("3. Buscar carro")
    print("4. Alugar carro")
    print("5. Devolver carro")
    print("0. Encerrar")
    print("-----------------")

    resposta = int(input("Digite um número: "))

    if resposta == 1:
        print("---ADICIONAR CARRO---")
        marcaDigitada = input("Marca: ")
        modeloDigitado = input("Modelo: ")
        anoDigitado = input("Ano: ")
        placaDigitada = input("Placa: ")

        carroUser = Carro(marcaDigitada.title(), modeloDigitado.title(), anoDigitado, placaDigitada)

        locadora.adicionar(carroUser)
    elif resposta == 2:
        locadora.listar_carros()
    elif resposta == 3:
        print("---BUSCAR CARRO---")
        placaa = input("Digite a placa: ")
        locadora.buscar(placaa)
    elif resposta == 4:
        print("---ALUGAR CARRO---")
        placaa = input("Digite a placa: ")
        locadora.alugar_carro(placaa)
    elif resposta == 5:
        print("---DEVOLVER CARRO---")
        placaa = input("Digite a placa: ")
        locadora.devolver_carro(placaa)
    elif resposta == 0:
        print("---SAINDO---")
        break
    else:
        print("ATENÇÃO: Digite um número válido!")