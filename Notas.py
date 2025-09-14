notas = []

for x in range(4):
    Nota = float(input("Digite a nota do aluno: "))
    notas.append(Nota)
    print("Armazenadas com sucesso!")

def Media(notas):
    soma = sum(notas)
    media = soma / len(notas)
    return round(media, 2)

def Maior(notas):
    maior = max(notas)
    return maior

def Menor(notas):
    menor = min(notas)
    return menor

def Situação(notas):
    if Media(notas) >= 7:
        return "Aprovado"
    else:
        return "Reprovado"
    

print("A média final das notas do aluno é :", Media(notas))
print("A maior nota  do aluno é :", Maior(notas))
print("A menor nota  do aluno é :", Menor(notas))
print("O aluno foi :", Situação(notas))
print("As notas do aluno foram :", notas)




