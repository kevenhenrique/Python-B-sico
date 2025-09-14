nome = input("Digite seu nome completo:")
nomeSeparado = nome.split()

FirstLastName = lambda nome: nomeSeparado[0] + "  " + nomeSeparado[3]

print("Seu primeiro e último nome é:",  FirstLastName(nome))


