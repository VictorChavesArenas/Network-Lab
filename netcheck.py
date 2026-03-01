import socket  # Capa 4: Para manejar puertos TCP/UDP
import os      # Para interactuar con el Sistema Operativo
import platform # Para saber si usas Windows o Linux

def comprobar_conectividad(ip):
    """
    Comprueba la Capa 3 (Red) usando el protocolo ICMP (Ping).
    """
    print(f"\n--- Analizando: {ip} ---")
    
    # Ajustamos el comando según tu sistema operativo
    parametro = "-n" if platform.system().lower() == "windows" else "-c"
    comando = f"ping {parametro} 1 {ip} > {os.devnull} 2>&1"
    
    estado = os.system(comando)
    
    if estado == 0:
        print(f"✅ Capa 3: Conexión ICMP exitosa (El host está vivo).")
        return True
    else:
        print(f"❌ Capa 3: El host no responde al ping.")
        return False

def escanear_puerto(ip, puerto):
    """
    Comprueba la Capa 4 (Transporte) intentando una conexión TCP.
    """
    # Creamos un 'socket' (un enchufe virtual)
    # AF_INET = IPv4 | SOCK_STREAM = TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1) # Esperamos solo 1 segundo
    
    resultado = sock.connect_ex((ip, puerto))
    
    if resultado == 0:
        print(f"🔓 Capa 4: Puerto {puerto} ABIERTO.")
    else:
        print(f"🔒 Capa 4: Puerto {puerto} CERRADO o filtrado.")
    
    sock.close()

# --- EJECUCIÓN ---
if __name__ == "__main__":
    objetivo = input("Introduce la IP o dominio a testear: ")
    
    if comprobar_conectividad(objetivo):
        # Si hay red, miramos puertos comunes
        print("Buscando servicios activos...")
        puertos_comunes = [22, 80, 443, 3389] 
        # 22: SSH | 80: HTTP | 443: HTTPS | 3389: Escritorio Remoto
        
        for p in puertos_comunes:
            escanear_puerto(objetivo, p)