mensagem = input("Digite a mensagem criptografada: ")

resultado = ""

for letra in mensagem:

    if letra.isupper():
        nova_letra = chr((ord(letra) - ord('A') - 3) % 26 + ord('A'))
        resultado += nova_letra

    elif letra.islower():
        nova_letra = chr((ord(letra) - ord('a') - 3) % 26 + ord('a'))
        resultado += nova_letra

    else:
        resultado += letra

print("Mensagem descriptografada:")
print(resultado)