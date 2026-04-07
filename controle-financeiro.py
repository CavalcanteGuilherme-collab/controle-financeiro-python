import subprocess
import math

subprocess.run('cls', shell=True)
gastos = []
investimentos = []

def valor_gasto():

    while True:

        valor = float(input('\nDigite o valor gasto: R$'))

        print('\n1 - Comida')
        print('2 - Transporte')
        print('3 - Lazer')
        print('4 - Investimento')   
        print('5 - Saúde')
        print('6 - Outros')

        categoria = str(input('\nEm que foi gasto: '))

        if categoria == '1':
            print('\nGasto registrado com sucesso!')
            gastos.append({'valor': valor, 'categoria': 'Comida'})
            break
        elif categoria == '2':
            print('\nGasto registrado com sucesso!')
            gastos.append({'valor': valor, 'categoria': 'Transporte'})
            break
        elif categoria == '3':
            print('\nGasto registrado com sucesso!')
            gastos.append({'valor': valor, 'categoria': 'Lazer'})
            break
        elif categoria == '4':
            print('\nGasto registrado com sucesso!')
            gastos.append({'valor': valor, 'categoria': 'Investimento'})
            break
        elif categoria == '5':
            print('\nGasto registrado com sucesso!')
            gastos.append({'valor': valor, 'categoria': 'Saúde'})
            break
        elif categoria == '6':
            print('\nGasto registrado com sucesso!')
            gastos.append({'valor': valor, 'categoria': 'Outros'})
            break
        else:
            print('\nOpção invalida')



    def sair():
        print('\n1 - Voltar ao menu')
        print('2 - Sair')
        fim = str(input('Escolha uma opção: '))

        if fim == '1':
            menu() 
        else:
          print('Saindo...')
    sair()

def investimento():

    capital = float(input('Digite o valor para investir: R$')) 

    print('1 - Poupança')
    print('2 - Cripto')
    print('3 - Ações')
    tipo_investimento = str(input('Qual o tipo de investimento? '))

    meses = int(input('Digite o numero de meses: '))

    def calcular_montante():
        if tipo_investimento == '1':
            taxa = 0.5 / 100
            investimentos.append({'tipo': 'Poupança', 'valor': capital})
        elif tipo_investimento == '2':
            taxa = 0.7 / 100
            investimentos.append({'tipo': 'Cripto', 'valor': capital})  
        else:
            taxa = 15 / 100
            investimentos.append({'tipo': 'Ações', 'valor': capital})

        montante = capital * math.pow(1+taxa, meses)
        return montante

    resultado = calcular_montante()
    if resultado is not None:
        print(f'{resultado:.2f}')

    

    def sair():
        print('Investimento registrado com sucesso!')
        print('1 - Voltar ao menu')
        print('2 - Sair')
        fim = str(input('Escolha uma opção: '))

        if fim == '1':
            menu() 
        else:
          print('Saindo...')
    sair()

def resumo():
    print('Resumo dos gastos e investimentos')
    for gasto in gastos:
        print(f"Gasto: R$ {gasto['valor']} - Categoria: {gasto['categoria']}")

    for investimento in investimentos:
        print(f"Investimento: R$ {investimento['valor']} - Tipo: {investimento['tipo']}")

    def sair():
        print('\n1 - Voltar ao menu')
        print('2 - Sair')
        fim = str(input('Escolha uma opção: '))
        if fim == '1':
            menu() 
        else:
            print('Saindo...')
    sair()

def limites():
    limite = float(input('Digite seu Limite Mensal: R$'))
    total_gastos = sum(gasto['valor'] for gasto in gastos)
    total_investimentos = sum(investimento['valor'] for investimento in investimentos)
    total_limite = total_gastos + total_investimentos

    if total_limite > limite:
        print('Você passou do limite mensal!!')
    else:
        print('Seus gastos estão dentro do seu limite mensal!!')

    print(f'Seu limite mensal é de: R$ {limite:.2f} e voce gastou R$ {total_limite:.2f}')

    def sair():
        print('\n1 - Voltar ao menu')
        print('2 - Sair')
        fim = str(input('Escolha uma opção: '))

        if fim == '1':
            menu() 
        else:
          print('Saindo...')
    sair()


def menu():

    print('\n_____MENU_____')
    print('1 - Valor Gasto')
    print('2 - Investimento')
    print('3 - Resumo')
    print('4 - Limite')
    print('5 - Sair')

    opcao = str(input('\nEscolhe uma opção: '))

    if opcao == '1':
        valor_gasto()
    elif opcao == '2':
        investimento()
    elif opcao == '3':
        resumo()
    elif opcao == '4':
         limites()
    elif opcao == '5':#Sair
        print('Saindo...')
    else:
        print('Opção Invalida!!!')
    
menu()


