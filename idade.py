idade = input("Digite a sua idade: ")
idade_int = int(idade)

if idade_int >= 60:
    print("Você é idoso.")
elif idade_int >= 18: 
    print("Você é maior de idade.")
else: 
    print("Você é menor de idade.")