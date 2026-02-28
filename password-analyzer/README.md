# Password Analyzer
Um script Python que analisa a força de senhas e gera hashes seguros para armazenamento.
O programa avalia critérios como tamanho da senha, uso de letras maiúsculas e minúsculas, números e caracteres especiais. Além disso, demonstra a geração de **hash seguro de senhas** utilizando **PBKDF2 + SHA-256**. Ferramenta desenvolvida em Python para fins educacionais de aprendizado em cibersegurança.

## Funcionalidades

- Avaliação de força da senha com base em cinco critérios
- Feedback detalhado com sugestões de melhoria
- Classificação em três níveis: Forte, Média ou Fraca
- Geração de hash criptográfico seguro com PBKDF2 + SHA-256 e salt aleatório
- Hash gerado apenas para senhas de nível Médio ou Forte

---

## Conceitos aplicados

**Expressões Regulares**: Utilizadas para verificar a presença de maiúsculas, minúsculas, números e caracteres especiais 
**Hashing com PBKDF2**: Algoritmo de derivação de chave que aplica SHA-256 com múltiplas iterações, dificultando ataques de força bruta
**Salt criptográfico**: Valor aleatório gerado com `os.urandom()` adicionado antes do hash, impedindo o uso de rainbow tables
**Segurança por nível** Hash só é gerado se a senha atingir nível mínimo, evitando armazenar senhas fracas

---

## Como usar

### Pré-requisitos

- Python 3.x

### Execução

```bash
python password_analyzer.py
```

O programa solicita a senha via terminal e exibe a análise em seguida.

### Exemplo de saída

```
Digite a senha para análise: MinhaSenh@123

Tamanho ideal para senha (12+)
Possui letras maiúsculas
Possui letras minúsculas
Possui números
Possui caracteres especiais
----------------------------------------
FORTE! Boa senha!

Nível da senha: FORTE

Hash gerado com segurança (PBKDF2):
Salt: 3a9f2c...
Hash: e8b1d4...
```

---

## Critérios de avaliação

| Critério | Pontos |
|---|---|
| 12 ou mais caracteres | 2 |
| Entre 8 e 11 caracteres | 1 |
| Letras maiúsculas | 1 |
| Letras minúsculas | 1 |
| Números | 1 |
| Caracteres especiais | 1 |

- 6 ou mais pontos: **Forte**
- 4 ou 5 pontos: **Média**
- Menos de 4 pontos: **Fraca**

---

## Estrutura do projeto

```
password-analyzer/
├── main.py
└── README.md
```

---

## Tecnologias

- Python 3
- `re` — expressões regulares
- `hashlib` — geração de hash criptográfico
- `os` — geração de salt aleatório

