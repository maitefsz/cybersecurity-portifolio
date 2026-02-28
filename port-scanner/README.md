# Port Scanner
Ferramenta de varredura de portas desenvolvida em Python para fins educacionais de aprendizado em cibersegurança. Realiza **banner grabbing** em portas abertas, identificando serviços e versões em execução em um host alvo.

## Funcionalidades

- Varredura de mais de 60 portas comumente utilizadas
- **Banner grabbing**: captura a mensagem de apresentação do serviço na porta aberta
- Suporte a IP único via terminal ou lista de IPs via arquivo
- Exportação dos resultados para arquivo `.txt`

---

## Conceitos aplicados

**Port Scanning**:Técnica para identificar quais portas estão abertas em um host
**Banner Grabbing**:Captura da mensagem enviada automaticamente por um serviço ao receber uma conexão, revelando nome e versão do software
**Sockets TCP**: Comunicação de baixo nível via `socket.AF_INET` e `socket.SOCK_STREAM`
**argparse**: Leitura de argumentos via linha de comando de forma estruturada

---

## Como usar

### Pré-requisitos

- Python 3.x
- Recomendado: executar pelo **PowerShell** (não pelo CMD)

### Instalação

```bash
git clone https://github.com/maitefsz/port-scanner.git
cd port-scanner
```

## Como usar

### Pré-requisitos
- Python 3.x
- Recomendado: executar pelo **PowerShell** (não pelo CMD)

### Execução

**Escanear um IP diretamente:**
```bash
python scanner.py -i 192.168.1.1
```

**Se o comando `python` não for reconhecido, use o caminho completo:**
```bash
& 'C:\Users\SeuUsuario\AppData\Local\Programs\Python\Python312\python.exe' scanner.py -i 192.168.1.1
```

**Ver ajuda:**
```bash
python scanner.py --help
```

### Formato do arquivo de IPs (`lista_ips.txt`)

```
IP 192.168.1.1
IP 192.168.1.2
```

---

## Saída

Os resultados são exibidos no terminal e salvos automaticamente em `servicos.txt`:

```
=== Scan: 192.168.1.1 ===
  Porta 22: SSH-2.0-OpenSSH_8.9p1 Ubuntu-3
  Porta 80: HTTP/1.1 200 OK
  Porta 3306: Banner não disponível
```

---

## Estrutura do projeto

```
port-scanner/
├── scanner.py       # Script principal
├── servicos.txt     # Gerado automaticamente após o scan
└── README.md
```

---

## Tecnologias usadas

- Python 3
- `socket` — comunicação de rede
- `argparse` — interface de linha de comando

---