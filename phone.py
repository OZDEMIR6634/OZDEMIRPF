print("bonjour")


import socket
import subprocess
import re
import platform

def get_network():
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)

    parts = local_ip.split(".")
    network = ".".join(parts[:3]) + ".0/24"

    return local_ip, network

def scan_network():
    local_ip, network = get_network()

    print("=" * 50)
    print("       SCANNER DES APPAREILS WIFI")
    print("=" * 50)
    print("Ton adresse IP :", local_ip)
    print("Réseau analysé :", network)
    print("\nRecherche des appareils...\n")

    system = platform.system()

    if system == "Windows":
        command = ["arp", "-a"]
    else:
        command = ["arp", "-a"]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    found = set()

    for line in result.stdout.splitlines():
        ips = re.findall(
            r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line
        )
        macs = re.findall(
            r"(?:[0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2}",
            line
        )

        if ips:
            ip = ips[0]
            mac = macs[0] if macs else "Inconnue"

            if ip.startswith(tuple(network.split(".")[:3])):
                try:
                    name = socket.gethostbyaddr(ip)[0]
                except socket.herror:
                    name = "Nom inconnu"

                found.add((ip, mac, name))

    print("APPAREILS TROUVÉS :\n")

    for ip, mac, name in sorted(found):
        print("IP :", ip)
        print("MAC :", mac)
        print("Nom :", name)
        print("-" * 30)

    print("\nScan terminé !")

scan_network()