# #Questao 1
# numero = int(input("Digite um número: "))
# if numero % 2 == 0:
#     print("O número é par.")
# else:
#     print("O número é ímpar.")

# #Questao 2
# primeiro_numero = int(input("Digite o primeiro número: "))
# segundo_numero = int(input("Digite o segundo número: "))
# if primeiro_numero > segundo_numero:
#     print(primeiro_numero)
# elif segundo_numero > primeiro_numero:
#     print(segundo_numero)

# #Questao 3
# letra = input("Digite uma letra: ").lower()
# if letra in 'aeiou':
#     print("A letra é uma vogal.")
# else:
#     print("A letra é uma consoante.")

#Questao 4
# parcial_1, parcial_2 = float(input("Digite sua primeira parcial: ")), float(input("Digite sua segunda parcial: "))
# media = (parcial_1 + parcial_2) / 2
# if media >= 7 and media < 10:
#     print("Aprovado")
# elif media < 7:
#     print("Reprovado")
# elif media == 10:
#     print("Aprovado com Distinção")

#Questao 5
# num1 = int(input("Digite o primeiro número: "))
# num2 = int(input("Digite o segundo número: "))
# num3 = int(input("Digite o terceiro número: "))
# if num1 > num2 and num1 > num3:
#     print(f"O maior número é: {num1}")
# elif num2 > num1 and num2 > num3:
#     print(f"O maior número é: {num2}")
# elif num3 > num1 and num3 > num2:
#     print(f"O maior número é: {num3}")
    
#Questao 6
# turno = input("Digite o turno (M para Matutino, V para Vespertino, N para Noturno): ").strip().upper()
# if turno == 'M':
#     print("Bom dia!")
# elif turno == 'V':
#     print("Boa tarde!")
# elif turno == 'N':
#     print("Boa noite!")
# else:
#     print("Turno inválido.") 

#Questao 7
# pergunta_telefone = input("Você telefonou para a vitima? (S/N): ").strip().lower()
# pergunta_local_crime = input("Você esteve na local do crime? (S/N): ").strip().lower()
# pergunta_mora_proximo = input("Você mora perto da vitima? (S/N): ").strip().lower()
# pergunta_devia = input("Você devia para a vitima? (S/N): ").strip().lower()
# pergunta_trabalhou = input("Você trabalhou com a vitima? (S/N): ").strip().lower()

# if pergunta_telefone == 's':
#     classificacao = 1
# if pergunta_local_crime == 's':
#     classificacao += 1
# if pergunta_mora_proximo == 's':
#     classificacao += 1
# if pergunta_devia == 's':
#     classificacao += 1
# if pergunta_trabalhou == 's':
#     classificacao += 1

# if classificacao == 2:
#     print("Suspeito")
# elif classificacao == 3 or classificacao == 4:
#     print("Cúmplice")
# elif classificacao == 5:
#     print("Assassino")

