Numeros = [21, 5, 34, 8, 16, 7, 3]

somaPar = sum(map(lambda n : n if n % 2 == 0 else 0, Numeros))
somaImpar = sum(map(lambda n : n if n % 2 != 0 else 0, Numeros))


listaPar = list(map(lambda n : n if n % 2 == 0 else 0, Numeros))
listaImpar = list(map(lambda n : n if n % 2 != 0 else 0, Numeros))

print(f' A  soma dos numeros pares é {somaPar} e dos ímpares é {somaImpar} ') 
print(f' A  lista dos numeros pares é {listaPar} e dos ímpares é {listaImpar} ') 

