import socket
import sys
import argparse
from datetime import datetime

# ==========================================
# 1. GESTION DES ARGUMENTS CLI (argparse)
# ==========================================
parser = argparse.ArgumentParser(
    description="Scanner de ports TCP simple en Python.",
    add_help=True
)

# On ajoute l'argument -t/--target. 'required=True' force sa présence.
parser.add_argument(
    "-t", "--target", 
    required=True, 
    help="Adresse IP ou nom de domaine de la machine cible"
)

# Lecture des arguments passés dans le terminal
try:
    args = parser.parse_args()
except SystemExit:
    # Si l'argument -t est manquant, argparse lève une exception SystemExit.
    # On intercepte pour afficher exactement le message personnalisé attendu.
    print("\nErreur : Veuillez spécifier une adresse IP cible avec l'option -t.")
    sys.exit(1)

# Récupération de la cible
cible = args.target

# ==========================================
# 2. CONFIGURATION DE LA CIBLE
# ==========================================
try:
    ip_cible = socket.gethostbyname(cible)
except socket.gaierror:
    print(f"\n[-] Erreur : Impossible de résoudre le nom d'hôte '{cible}'.")
    sys.exit(1)

print("-" * 50)
print(f"[*] Scan de la cible : {ip_cible}")
print(f"[*] Heure de début : {datetime.now()}")
print("-" * 50)

# ==========================================
# 3. BOUCLE DE SCAN (TCP Connect Scan)
# ==========================================
try:
    # On scanne une petite plage de ports pour le TP (de 20 à 1024)
    for port in range(20, 1025):
        # Création du socket TCP
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # On définit un timeout très court (0.5s) pour ne pas attendre éternellement
        sock.settimeout(0.5) 
        
        # connect_ex() renvoie 0 si la connexion réussit
        resultat = sock.connect_ex((ip_cible, port))
        
        if resultat == 0:
            print(f"[+] Le port {port} est OUVERT")
            
        sock.close()

except KeyboardInterrupt:
    print("\n[-] Scan interrompu par l'utilisateur (Ctrl+C).")
    sys.exit(0)
except socket.error:
    print("\n[-] Impossible de se connecter au serveur.")
    sys.exit(1)

print("-" * 50)
print("[*] Scan terminé.")