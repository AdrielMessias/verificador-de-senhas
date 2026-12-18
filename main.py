import getpass

senha = getpass.getpass ("Digite sua senha: ")

print(len(senha))

contador = 0
maiusculas = 0
minusculas = 0
especiais = 0

for caracteres in senha:
    if caracteres.isdigit():
        contador += 1
    if caracteres.isupper():
        maiusculas += 1
    if caracteres.islower():
        minusculas += 1
    if not caracteres.isalnum():
        especiais += 1

if len (senha) >=12 and contador >= 1 and maiusculas >= 1 and minusculas >= 1 and especiais >= 1:
    print("Senha Forte")
elif len (senha) >= 8 and contador >= 1:
    print("Senha Média")
else:
    print("Senha Fraca")

print("Quantidade de números:", contador)
print("Quantidade de letras maiúsculas", maiusculas)
print("Quantidade de letras minusculas", minusculas)
print("Quantidade de caracteres especiais", especiais)

if len(senha) < 12:
    print("Aumente a quantidade de caracteres.")
if contador == 0:
    print("Acrescente números")
if maiusculas == 0:
    print("Acrescente letras maiúsculas")
if minusculas == 0:
    print("Acrescente letras minúsculas")
if especiais == 0:
    print("Acrescente caracteres especiais")



