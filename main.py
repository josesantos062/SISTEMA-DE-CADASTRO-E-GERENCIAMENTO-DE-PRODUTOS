from funcoes import *

print('### 🚗🚗 CONCESSIONÁRIA DE CARROS 🚗🚗 ###')

while True:
    menu()
    opcoes = input('Informe a opção escolhida: ')
    try:
        match opcoes:
            case '1':
                cadastrar_carro()

            case '2':
                listar_carros()

            case '3':
                nome_buscar = input('Informe o nome do carro: ')
                codigo_buscar = int(input('Informe o codigo do carro: '))
                buscar_carro(nome_buscar,codigo_buscar)

            case '4':
                nome_atualizar = input('Informe o nome do carro: ')
                codigo_atualizar = int(input('Informe o codigo do carro: '))
                atualizar_carro(nome_atualizar,codigo_atualizar)

            case '5':
                nome_remover = input('Informe o nome do carro que deseja remover: ')
                codigo_remover = int(input('Informe o codigo do carro que deseja remover: '))
                remover_carro(nome_remover,codigo_remover)

            case '6':
                relatorio_estoque()

            case '0':
                print('Volte sempre!!')
                break

            case _:
                print('Opção invalida!!')
    except ValueError:
        print('\nDIGITE UM NUMERO VALIDO!!')
                
            
