print("Main menu")
print("--------------------")
print("1 - para adição")
print("2 - para subtração")
print("3 - para multiplicação")
print("4 - para divisão")   
op = int(input("Escolha a operação: "))
print("--------------------")
print("Agora digite os números que vão ser operador")
n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

op1 = lambda n1, n2: n1 + n2  
op2 = lambda n1, n2: n1 - n2
op3 = lambda n1, n2: n1 * n2 
op4 = lambda n1, n2: n1 / n2

if op == 1:
     print("O resultado da soma é: ", op1(n1, n2))
elif op == 2: 
     print("O resultado da subtração é: ", op2(n1, n2))
elif op == 3:
     print("O resultado da multiplicação é: ", op3(n1, n2) )
elif op == 4:
     print ("O resultado da divisão é: ", op4(n1, n2))
else:
    print("Operação inválida")
#Adicionei tratamento de erro para caso o usuário digite uma operação inválida





