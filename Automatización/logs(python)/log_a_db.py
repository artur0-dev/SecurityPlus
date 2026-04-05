import json
import sqlite3
import os
import re
from datetime import datetime

DB_PATH = "/logs.db"
db = sqlite3.connect(DB_PATH)
cursor = db.cursor()

def limpiar_log(ruta):
    try:
        if os.path.exists(ruta):
            with open(ruta, 'w') as f:
                f.truncate(0)
            print(f"[+] Log vaciado: {ruta}")
    except Exception as e:
        print(f"[-] No se pudo vaciar {ruta}: {e}")

# ================= SURICATA =================
def parse_suricata():
    ruta = "/var/log/suricata/fast.log"
    if os.path.exists(ruta):
        with open(ruta) as f:
            for line in f:
                try:
		    #Separa en partes para luego meter en cada campo
                    fecha_hora = line.split(".")[0]
                    iporigen = line.split()[-3]
                    ipdest = line.split()[-1]
                    protocolo = line.split()[-4]
                    firma = line.split("[**]")[1]
                    prioridad = line.split("[Priority: ")[1].split("]")[0]
                    cursor.execute("""
                        INSERT OR IGNORE INTO alertas_suricata
                        (fecha_hora, ip_origen, ip_destino, protocolo, firma, severidad)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (fecha_hora, iporigen, ipdest, protocolo, firma, prioridad))
                except: continue
    limpiar_log(ruta)
    limpiar_log("/var/log/suricata/eve.json")
    limpiar_log("/var/log/suricata/stats.log")
# ================= MODSECURITY =================
def parse_modsec():
    ruta = "/var/log/modsec_audit.log"
    ruta1 = "/var/log/apache2/modsec_plain.log"
    # ---------------- LISTA DE RUTAS DE RECON ----------------
    recon_paths = [
        "/.git", "/.env", "/wp-admin", "/wp-login", "/phpmyadmin",
        "/admin", "/config", "/backup", "/old", "/test",
        "/.htaccess", "/.ssh", "/credentials", "/robots.txt",
        "/bins", "/bin"
    ]

    # ---------------- LEEMOS EL LOG ----------------
    with open(ruta, encoding="utf-8", errors="ignore") as archivo:
        for linea in archivo:
            try:
                datos = json.loads(linea)

                # ---------------- DATOS DE TRANSACCIÓN ----------------
                transaction = datos.get("transaction", {})
                ip = transaction.get("remote_address", "")
                mensajes = datos.get("audit_data", {}).get("messages", [])
                if not mensajes:
                    continue
                # ---------------- PUNTUACIÓN Y TIPO DE ATAQUE ----------------
                score_total = 0
                tipo_ataque = "Otro"
                for msg in mensajes:
                    msg_str = str(msg)

                    # Tipo de ataque
                    if "attack-xss" in msg_str:
                        tipo_ataque = "XSS"

                    elif "attack-sqli" in msg_str:
                        tipo_ataque = "SQLI"

                    elif "attack-php" in msg_str:
                        tipo_ataque = "PHP"
                        # Score
                    if "Total Score:" in msg_str:
                        try:
                            numero = msg_str.split("Total Score:")[1].split(")")[0].strip().split()[0]
                            score_total = int(numero)
                        except:
                            score_total = 0

                # ---------------- URL ----------------
                request = datos.get("request", {}).get("request_line", "")
                partes = request.split()
                url = partes[1] if len(partes) > 1 else ""


                if url.lower() in ["/login.php", "/contacto.php"]:
                    continue

                # ---------------- RECON ----------------
                es_recon = any(path in url.lower() for path in recon_paths)
                if es_recon:
                    tipo_ataque = "RECON"

                # ---------------- FECHA ----------------
                fecha_str = transaction.get("time", "")
                fecha = datetime.strptime(fecha_str.split(".")[0], "%d/%b/%Y:%H:%M:%S")
                fecha = fecha.strftime("%Y-%m-%d %H:%M:%S")

                # ---------------- INSERT DB ----------------
                cursor.execute("""
                    INSERT INTO modsecurity_logs
                    (fecha, ip_cliente, url, tipo_ataque, puntos, estado)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    fecha,
                    ip,
                    url,
                    tipo_ataque,
                    score_total,
                    datos.get("response", {}).get("status", 0)
                ))

            except Exception as e:
                print("Error:", e)
                continue

    limpiar_log(ruta)
    limpiar_log(ruta1)

# ================= FAIL2BAN =================
def parse_fail2ban():
    ruta = "/var/log/fail2ban.log"
    if os.path.exists(ruta):
        with open(ruta) as f:
            for line in f:
                if " Ban " in line:
                    try:
			#Separa en partes para luego meter en cada campo
                        parts = line.split()
                        fecha = parts[0]+" "+parts[1]
                        jail = parts[5]
                        ip = parts[-1]
                        cursor.execute("INSERT OR IGNORE INTO bans_fail2ban (fecha, jail, ip) VALUES (?, ?, ?)", (fecha, jail, ip))
                    except: continue
        limpiar_log(ruta)
#-------------------------
def parse_authlog():
    ruta = "/var/log/auth.log"
    with open(ruta) as f:
        for line in f:
            try:
                #Pillo lo que fallan la pass
                if "Failed password" not in line:
                    continue

                # ================= FECHA =================
                fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                partes = line.split()

                # ================= IP =================
               	#Ej: Failed password for root from 1.2.3.4 pilla la ip
                if "from" not in partes:
                    continue
                ip = partes[partes.index("from") + 1]

                # ================= USUARIO =================
                #Ej: Failed password for root from 1.2.3.4, pilla el usuario
                if "invalid" in partes:
                    usuario = partes[partes.index("user") + 1]
                    tipo = "Usuario distinto"
                else:
                    usuario = partes[partes.index("for") + 1]
                    tipo = "Fail"

                # ================= INSERT =================
                cursor.execute("""
                    INSERT INTO ssh_authlogs (fecha, ip, usuario, tipo)
                    VALUES (?, ?, ?, ?)
                """, (
                    fecha,
                    ip,
                    usuario,
                    tipo
                ))

            except Exception as e:
                print("Error authlog:", e)

    limpiar_log(ruta)
#----------------------
parse_suricata()
parse_modsec()
parse_fail2ban()
parse_authlog()

db.commit()
cursor.close()
db.close()
