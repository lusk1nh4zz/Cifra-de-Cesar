import sys

if len(sys.argv) != 4:
    print("O comando foi digitado incorretamente!")
    sys.exit()

def criptografar_char(char, shift):
    base = ord("A")
    novo_index = (ord(char) - base + shift) % 26
    novo_ascii = novo_index + base
    return chr(novo_ascii)

def criptografar_mensagem(message, shift):
    mensagem_criptografada = ""
    for char in message:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            novo_index = (ord(char) - base + shift) % 26
            mensagem_criptografada += chr(novo_index + base)
        else:
            mensagem_criptografada += char
    return mensagem_criptografada

def descriptografar_mensagem(message, shift):
    mensagem_descriptografada = ""
    for char in message:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            novo_index = (ord(char) - base - shift) % 26
            mensagem_descriptografada += chr(novo_index + base)
        else:
            mensagem_descriptografada += char
    return mensagem_descriptografada

acao = sys.argv[1]
mensagem = sys.argv[2]
chave = int(sys.argv[3])

if acao == "-e":
    resultado = criptografar_mensagem(mensagem, chave)
    print(f"Mensagem criptogradada: {resultado}")
elif acao == "-d":
    resultado = descriptografar_mensagem(mensagem, chave)
    print(f"Mensagem descriptografada: {resultado}")
else:
    print("Ação inválida (utilize -e ou -d)!")