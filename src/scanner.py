import socket
import sys
from datetime import datetime

def validate_target(target):
    """Verifica si el objetivo es una IP o dominio válido."""
    try:
        # Intenta resolver el host para verificar validez
        socket.gethostbyname(target)
        return True
    except socket.gaierror:
        return False

def port_scanner():
    print("-" * 50)
    print("PyAudit-Scanner - Módulo de Reconocimiento")
    print("-" * 50)

    # Entrada dinámica del usuario
    target = input("👉 Introduce la IP o dominio a auditar: ")
    
    if not validate_target(target):
        print(f"\n[!] ERROR: '{target}' no es un objetivo válido.")
        sys.exit()

    print(f"\n[*] Iniciando escaneo en: {target}")
    print(f"[*] Hora: {datetime.now().strftime('%H:%M:%S')}\n")

    # Puertos comunes para una auditoría rápida
    common_ports = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 3389]

    try:
        for port in common_ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1) # Un segundo es estándar para redes estables
            
            # connect_ex devuelve 0 si hay conexión exitosa
            result = s.connect_ex((target, port))
            if result == 0:
                print(f"[+] Puerto {port:5}: ABIERTO")
            s.close()
            
    except KeyboardInterrupt:
        print("\n[!] Escaneo detenido por el usuario.")
        sys.exit()
    except Exception as e:
        print(f"\n[!] Error crítico: {e}")
        sys.exit()

    print("\n[*] Auditoría finalizada.")

if __name__ == "__main__":
    port_scanner()
