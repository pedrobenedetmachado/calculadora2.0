n1 = int(input('primeiro numero: '))
n2 = int(input('segundo numero: '))
opçao = 0
while opçao !=5:
    print('''[1]: somar
[2]: multiplicar
[3]: maior
[4]: novos numeros
[5]: sair do programa''')
    print('=-' * 20)
    opçao = int(input('qual é a sua opcção?: '))
    if opçao == 1:
        soma = n1 + n2
        print(f'{n1} + {n2} é = {soma}')
    elif opçao == 2:
        multiplica = n1 * n2
        print(f'{n1} x {n2} é = {multiplica}')
    elif opçao == 3:
        if n1 > n2:
            maior = n1
            print(f'{maior} é maior')
        if n2 > n1:
            maior = n2
            print(f'{maior} é maior')
        else:
            print('os dois são iguais')
    elif opçao == 4:
        n1 = int(input('primeiro numero: '))
        n2 = int(input('segundo numero: '))
    else:
        print('opçao invalida!')
    print('=-' * 20)
print('fim do programa!')