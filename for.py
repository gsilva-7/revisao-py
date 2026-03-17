# for i in range(5):
#     print(i+1)

# for i in range(1,11):
#     print(i)

# contador = 1

# while contador <= 5:
#     print(contador)
#     contador += 1

# EXERCICIO 1

# nomeUsuario = input("Digite seu nome: ")
# idadeUsuario = int(input("Digite sua idade: "))

# print(f"Olá {nomeUsuario}! Você tem {idadeUsuario} anos.")

# EXERCÍCIO 2

# numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# for numero in numeros:
#     print(numero)

# EXERCÍCIO 2.1

# numeros = []

# for i in range(10):
#     n = int(input("Digite um número: "))
#     numeros.append(n)

# print(numeros)

# EXERCICIO 3

# dados = {
#     'Nome': 'Guilherme',
#     'Idade': 19,
#     'Cidade': 'Ponta Grossa'
# }

# for chave, valor in dados.items():
#     print(f"{chave}: {valor}")

# EXERCICIO 4

# notaAluno = float(input("Digite uma nota: "))

# if notaAluno < 0 or notaAluno > 10:
#     print("Nota inválida")
# elif notaAluno >= 7:
#     print("Aprovado(a).")
# elif notaAluno >= 5:
#     print("Recuperação.")
# else:
#     print("Reprovado(a).")

# # EXERCICIO 5

# contador = 1

# while contador <= 20:
#     print(contador)
#     contador += 1

# EXERCICIO 6

# alunos = []

# for i in range(3):

#     nome = input(f"Digite o nome do aluno {i + 1}: ")
#     nota1 = float(input("Digite a nota 1: "))
#     nota2 = float(input("Digite a nota 2: "))

#     aluno = {
#         "nome": nome,
#         "nota 1": nota1,
#         "nota 2": nota2
#     }

#     alunos.append(aluno)

# for aluno in alunos:
#     print(f"Nome: {aluno['nome']}")

#     media = (aluno[nota1] + aluno[nota2]) / 2
#     print(f"Média {media:.2f}")

#     if media >= 7:
#         print("Situação: Aprovado")
#     elif media >= 5:
#         print("Situação: Recuperação")
#     else:
#         print("Situação: Reprovado")

    

# EXERCICIO 7

# numeros = []

# for i in range(10):
#     n = int(input(f"Digite o {i + 1} número: "))
#     numeros.append(n)

# maiorNumero = max(numeros)
# menorNumero = min(numeros)
# mediaNumeros = sum(numeros) / len(numeros)


# print(numeros) 
# print(f"O maior número da lista é: {maiorNumero}.")
# print(f"O maior número da lista é: {menorNumero}.")
# print(f"Média: {mediaNumeros}")

# EXERCICIO 8

# nome = input("Digite o nome do produto: ")
# quantidade = int(input("Digite a quantidade em estoque: "))
# preco = float(input("Digite o preço do produto (unidade): "))

# produto = {
#     "nome": nome,
#     "quantidade": quantidade,
#     "preço": preco
# }

# print(produto)

# if quantidade < 5:
#     print(f"{quantidade} em estoque. Estoque baixo.")

# totalEstoque = quantidade * preco

# print(f"Valor total em estoque (R$): {totalEstoque}R$")

# EXERCICIO 9

# numeros = []

# for i in range(10):
#     num = int(input(f"Digite o {i + 1} número: "))
#     numeros.append(num)

# numerosPares = []

# for n in numeros:
#     if n % 2 == 0:
#         numerosPares.append(n)

# print(f"Números: {numeros}")
# print(f"Números pares: {numerosPares}")

# EXERCICIO 10

# usuarios = []

# for i in range(3):

#     user = input("Digite o usuário: ")
#     senha = input("Digite a senha: ")

#     usuario = {
#         "usuario": user,
#         "senha": senha
#     }

#     usuarios.append(usuario)

# for usuario in usuarios:

#     print(f"Usuário: {usuario['usuario']}")

#     senhaDigitada = input("Digite a senha: ")

#     if senhaDigitada != senha:
#         print("Senha inválida.")
#     else:
#         print("Senha correta.")

    