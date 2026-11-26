from random import randint
lista_carros = []

def menu():
    print('''
1 - Cadastrar carro
2 - Listar carros
3 - Buscar carro
4 - Atualizar carro
5 - Remover dados de carro
6 - Relatorio de estoque
0 - Sair''')
    

def separacao_funcoes():
    print('-' * 50)



def printar_informacoes_carros(carro):
    separacao_funcoes()
    print(f'Codigo: {carro['codigo']}')
    print(f'Nome: {carro['nome']}')
    print(f'marca: {carro['marca']}')
    print(f'Quantidade: {carro['quantidade']}')
    print(f'Valor {carro['valor']}')
    separacao_funcoes()


def cadastrar_carro():
    nome = input('Informe o nome do carro: ')
    marca = input('Informe o nome da marca: ')
    quantidade = int(input('Informe a quantidade de carros: '))
    valor = int(input('Informe o valor do carro: '))

    carro = {
        'codigo': randint(1000, 9999),
        'nome': nome,
        'marca': marca,
        'quantidade': quantidade,
        'valor': valor
    }
    lista_carros.append(carro)

    print('\ncarro cadastrado!!')


def listar_carros():
    if len(lista_carros) >= 1:
        for carro in lista_carros:
            printar_informacoes_carros(carro)
        return
    
    print('\nNão a carros cadastrados!!')


def buscar_carro(nome,codigo):
    if len(lista_carros) >= 1:
        for carro in lista_carros:
            if nome == carro['nome'] or codigo == carro['codigo']:
                printar_informacoes_carros(carro)
            else:
                print('Não existe esse carro cadastrado! Tente novamente!!')
            return
        
    print('\nNão a carros cadastrados!!')
        

def atualizar_carro(nome,codigo):
    if len(lista_carros) >= 1:
        for carro in lista_carros:
            if nome == carro['nome'] or codigo == carro['codigo']:
                carro_alterado = input('''
1 - Nome
2 - marca
3 - Quantidade
4 - Preço
                                         
Oque deseja alterar: ''')
                
                match carro_alterado:
                    case '1':
                        nome_novo = input('\nQual o novo carro: ')
                        carro['nome'] = nome_novo
                        return

                    case '2':
                        marca_nova = input('Informe o nome da nova marca: ')
                        carro['marca'] = marca_nova
                        return

                    case '3':
                        quantidade_nova = int(input('Informe a nova quantidade: '))
                        carro['quantidade'] = quantidade_nova
                        return

                    case '4':
                        preco_novo = float(input('Informe o novo preço do carro: '))
                        carro['valor'] = preco_novo
                        return
                    case _:
                        print('Opção invalida!!')
                
                print('\ncarro atualizado!!')
                    
            else:
                print('Não a carro cadastrado com esse nome ou codigo!!')
                return

    print('\nNão a carros cadastrados!!')
                    

def remover_carro(nome,codigo):
    if len(lista_carros) >= 1:
        for carro in lista_carros:
            if nome == carro['nome'] or codigo == carro['codigo']:
                lista_carros.remove(carro)
                print('\ncarro removido!!')
            else:
                print('Não a carro cadastrado com esse nome!!')

            return
            
    print('\nNão a carros cadastrados!!')
                


def relatorio_estoque():
    quantidade_total = 0
    valor_total = 0
    if len(lista_carros) >= 1:
        for carro in lista_carros:
            quantidade_total += carro['quantidade']
            valor_total += carro['valor']
        print(f'Quantidade total de carros: {quantidade_total}')
        print(f'Valor total dos carros: {valor_total}')
        return


    print('\nNão a carros cadastrados!!')
        


