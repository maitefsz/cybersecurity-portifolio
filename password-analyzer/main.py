import re
import hashlib
import os

def analisar_senha(senha):
    pontos = 0
    feedback = []

    if len(senha) >= 12:
        pontos += 2
        print("Tamanho ideal para senha (12+)✅")
    elif len(senha) >=8:
        pontos += 1
        print("⚠️ Tamanho bom, mas 12+ é melhor")
    else: 
        print("❌ Muito curta")
        feedback.append("Aumente para pelo menos 8 caracteres")

    if re.search(r"[A-Z]", senha):
        pontos += 1
        print("Possui letras maiúsculas ✅")
    else:
        feedback.append("Adicione letras maiúsculas")

    if re.search(r"[a-z]", senha):
        pontos += 1
        print("Possui letras minúsculas ✅")
    else:
        feedback.append("Adicione letras minúsculas")

    if re.search(r"\d", senha):
        pontos += 1
        print("Possui números ✅")
    else:
        feedback.append("Inclua números")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", senha):
        pontos += 1
        print("Possui caracteres especiais ✅")
    else:
        feedback.append("Falta caracteres especiais")

    print("-" * 40)
    
    if pontos >= 6:
        print("FORTE! Boa senha!")
        nivel = "FORTE ✅"
    elif pontos >= 4:
        print("MÉDIA - Pode melhorar")
        nivel = "MÉDIA ⚠️"
    else:
        print("FRACA - Recomendo trocar")
        print("Senhas fracas são mais vulneráveis a ataques de força bruta.")
        nivel = "FRACA ❌"

    return nivel, feedback

# Gera hash seguro usando PBKDF2 + SHA-256. A senha não fica armazenada. 
def gerar_hash(senha):
    salt = os.urandom(16)
    hash_senha = hashlib.pbkdf2_hmac(
        'sha256',
        senha.encode(),
        salt,
        100000
    )
    return salt.hex(), hash_senha.hex()

# Programa principal
senha = input("Digite a senha para análise: ")

nivel, dicas = analisar_senha(senha)

print(f"\nNível da senha: {nivel}")

if dicas:
    print("\nSugestões:")
    for dica in dicas:
        print(f"- {dica}")

# Geração de hash apenas se a senha não for fraca
if nivel != "FRACA ❌":
    salt, hash_senha = gerar_hash(senha)
    print("\n🔐 Hash gerado com segurança (PBKDF2):")
    print(f"Salt: {salt}")
    print(f"Hash: {hash_senha}")
else:
    print("\n❌ Hash não gerado por segurança.")
