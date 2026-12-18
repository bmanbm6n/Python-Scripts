"""
Agent réseau simple : l'IA décide elle-même quels tests lancer
(ping, test de port, résolution DNS), lit les résultats, puis rédige un rapport.

Installation :  pip install anthropic
Clé API :       export ANTHROPIC_API_KEY="ta_cle"   (Windows : set ANTHROPIC_API_KEY=ta_cle)
Lancement :     python agent_reseau.py
"""

import platform
import socket
import subprocess

import anthropic

MODELE = "claude-sonnet-5-5"

# Liste des équipements à vérifier : adapte-la à ton réseau
EQUIPEMENTS = """
- Routeur principal : 192.168.1.1 (interface web sur le port 80)
- Serveur de fichiers : 192.168.1.10 (SSH sur 22, partage SMB sur 445)
- Imprimante : 192.168.1.50
- Accès Internet : vérifier google.com (DNS + HTTPS 443)
"""


# ---------------------------------------------------------------------------
# 1. LES OUTILS : de vraies fonctions Python que l'agent peut appeler
# ---------------------------------------------------------------------------

def ping(hote: str) -> str:
    """Envoie 3 pings et renvoie le résumé."""
    option = "-n" if platform.system() == "Windows" else "-c"
    try:
        res = subprocess.run(["ping", option, "3", hote],
                             capture_output=True, text=True, timeout=15)
        etat = "JOIGNABLE" if res.returncode == 0 else "INJOIGNABLE"
        return f"{etat}\n{res.stdout[-400:]}"
    except subprocess.TimeoutExpired:
        return "INJOIGNABLE (délai dépassé)"


def tester_port(hote: str, port: int) -> str:
    """Vérifie si un port TCP est ouvert."""
    try:
        with socket.create_connection((hote, port), timeout=3):
            return f"Port {port} OUVERT sur {hote}"
    except OSError as e:
        return f"Port {port} FERMÉ ou filtré sur {hote} ({e})"


def resoudre_dns(nom: str) -> str:
    """Résout un nom de domaine en adresse IP."""
    try:
        return f"{nom} -> {socket.gethostbyname(nom)}"
    except socket.gaierror as e:
        return f"Échec DNS pour {nom} ({e})"


# Description des outils pour l'IA (c'est ce qu'elle « voit »)
OUTILS = [
    {
        "name": "ping",
        "description": "Ping un hôte (IP ou nom) pour savoir s'il est joignable.",
        "input_schema": {
            "type": "object",
            "properties": {"hote": {"type": "string"}},
            "required": ["hote"],
        },
    },
    {
        "name": "tester_port",
        "description": "Teste si un port TCP est ouvert sur un hôte.",
        "input_schema": {
            "type": "object",
            "properties": {"hote": {"type": "string"}, "port": {"type": "integer"}},
            "required": ["hote", "port"],
        },
    },
    {
        "name": "resoudre_dns",
        "description": "Résout un nom de domaine en adresse IP.",
        "input_schema": {
            "type": "object",
            "properties": {"nom": {"type": "string"}},
            "required": ["nom"],
        },
    },
]

FONCTIONS = {"ping": ping, "tester_port": tester_port, "resoudre_dns": resoudre_dns}


# ---------------------------------------------------------------------------
# 2. LA BOUCLE AGENTIQUE : penser -> agir -> observer -> recommencer
# ---------------------------------------------------------------------------

def lancer_agent(max_tours: int = 15) -> None:
    client = anthropic.Anthropic()
    messages = [{
        "role": "user",
        "content": (
            "Tu es un technicien réseau. Vérifie ces équipements avec tes outils, "
            "fais des tests complémentaires si un résultat est suspect, puis rédige "
            "un rapport court en français : état de chaque équipement, problèmes "
            "trouvés et causes probables, actions recommandées.\n" + EQUIPEMENTS
        ),
    }]

    for tour in range(1, max_tours + 1):
        reponse = client.messages.create(
            model=MODELE, max_tokens=2000, tools=OUTILS, messages=messages
        )
        messages.append({"role": "assistant", "content": reponse.content})

        # L'agent a fini : il affiche son rapport
        if reponse.stop_reason != "tool_use":
            print("\n========== RAPPORT ==========\n")
            print("".join(b.text for b in reponse.content if b.type == "text"))
            return

        # Sinon, on exécute chaque outil demandé et on lui renvoie le résultat
        resultats = []
        for bloc in reponse.content:
            if bloc.type == "tool_use":
                print(f"[tour {tour}] {bloc.name}({bloc.input})")
                sortie = FONCTIONS[bloc.name](**bloc.input)
                resultats.append({
                    "type": "tool_result",
                    "tool_use_id": bloc.id,
                    "content": sortie,
                })
        messages.append({"role": "user", "content": resultats})

    print("Arrêt : nombre maximal de tours atteint.")


if __name__ == "__main__":
    lancer_agent()
