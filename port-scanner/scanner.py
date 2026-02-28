import socket
import argparse

PORTS = sorted(set([
    21, 22, 23, 25, 53, 80, 110, 111, 135, 139,
    143, 161, 194, 389, 443, 445, 514, 515, 587, 631,
    636, 666, 993, 995, 1080, 1433, 1521, 2049, 3306, 3389,
    5432, 5900, 6379, 6660, 8000, 8080, 8443, 8888, 9100, 9418,
    9999, 10000, 10250, 10255, 11211, 27017, 28015, 33060, 50070, 54321,
    2375, 3198, 5601, 5672, 5984, 7077, 8008, 8081, 8123, 8333,
    8880, 9000, 9042, 9160, 9200, 9300
]))

def get_banner(sock):
    # Tenta capturar o banner do serviço
    try:
        sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
        return sock.recv(1024).decode("utf-8", errors="ignore").strip()
    except (socket.timeout, OSError):
        return "Banner não disponível"

def scan_ports(ip, output_file="servicos.txt"):
    print(f"\n[*] Iniciando scan em {ip} — {len(PORTS)} portas\n")
    open_ports = []

    for porta in PORTS:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(1)
                resultado = sock.connect_ex((ip, porta))

                if resultado == 0:
                    banner = get_banner(sock)
                    print(f"  [ABERTA] Porta {porta} — {banner}")
                    open_ports.append((porta, banner))

        except OSError as e:
            print(f"  [ERRO] Porta {porta}: {e}")

    # Salva os resultados
    if open_ports:
        with open(output_file, "a") as f:
            f.write(f"\n=== Scan: {ip} ===\n")
            for porta, banner in open_ports:
                f.write(f"  Porta {porta}: {banner}\n")
        print(f"\n[*] Resultados salvos em '{output_file}'")
    else:
        print("\n[*] Nenhuma porta aberta encontrada.")

def parse_file(filepath):
    # Lê IPs de um arquivo, um por linha ou no formato 'IP: x.x.x.x'.
    ips = []
    try:
        with open(filepath, "r") as f:
            for linha in f:
                partes = linha.strip().split()
                if len(partes) >= 2:
                    ips.append(partes[1])
                elif len(partes) == 1:
                    ips.append(partes[0])
    except FileNotFoundError:
        print(f"[ERRO] Arquivo '{filepath}' não encontrado.")
    return ips

def main():
    parser = argparse.ArgumentParser(description="Port Scanner simples para fins educacionais.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-i", "--ip", help="IP alvo direto (ex: 192.168.1.1)")
    group.add_argument("-f", "--file", help="Arquivo com lista de IPs")
    args = parser.parse_args()

    if args.ip:
        scan_ports(args.ip)
    elif args.file:
        for ip in parse_file(args.file):
            scan_ports(ip)

if __name__ == "__main__":
    main()