# Exercício 1:
'''
notas = [7.5, 8.0, 6.0, 9.5, 5.0]
notas.append(8.5)
notas.insert(4, 6.5)
notas.remove(5.0)
notas.sort(reverse=True)
max_notas = max(notas)
min_notas = min(notas)
print(notas, "A maior nota é:", {max_notas},  "A menor nota é:", {min_notas})

#Segunda forma de resolução:
notas = [7.5, 8.0, 6.0, 9.5, 5.0]
notas.append(8.5)
notas[4]=6.5
notas.sort(reverse=True)
max_notas = max(notas)
min_notas = min(notas)
print(notas)
print(f"A maior nota é: {max_notas}")
print(f"A menor nota é: {min_notas}")
'''

#Exercício 2:
'''
colegas=['Lara', 'Pedro', 'Victor', 'Bernardo', 'Gabriel']
for i, colega in enumerate(colegas):
    i+=1
    print(f'Aluno {i}: {colega}')
'''

#Exercício 3:
'''
numeros = [3, 17, 8, 42, 5, 100, 23, 66, 11, 99]
numeros.sort() #Eu coloquei para uma melhor visualização.

lista=[]
for numero in numeros:
    if numero%2==0:
        lista.append(numero)
print(f' Números pares dessa lista: {lista}')

nova_lista=[]
for numero in numeros:
    if numero>20:
        nova_lista.append(numero)
print(f' Números maiores que 20 nessa lista: {nova_lista}')
        
total = sum(numeros)
print(f' Total da soma dos números contido na lista principal: {total}')
'''

#Exercício 4:
'''
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numeros[:4])
print(numeros[7:])
print(numeros[1:11:2])
'''

#Exercício 5:
chamada = [['Ana', 8.5],['Bento',9.0],['Catarina',9.5],['Richard', 7.8]]
print(chamada[0], chamada[1], chamada[2], chamada[3])
