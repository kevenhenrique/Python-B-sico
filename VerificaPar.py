num = int(input("Digite um número: "))
num2 = int(input("Digite um número: "))


def Verifica(num):
    if num % 2 ==0:
        return "Par"
    else:
        return "Ímpar"
print(Verifica(num))
print(Verifica(num2))
