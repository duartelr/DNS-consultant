import os
import time
import socket
import requests

def consultar_host():
    print()
    host = input("Digite o domínio ou host: ")

    try:
        ip = socket.gethostbyname(host)
        externo = requests.get("https://api.ipify.org").text

        print("\nResultado:")
        print(f"Host: {host}")
        print(f"IP do host: {ip}")
        print(f"Seu IP externo: {externo}")

    except:
        print("Host inválido.")

def menu():
    while True:

        os.system("cls" if os.name == "nt" else "clear")

        print("#####################")
        print("Consulta DNS")
        print("#####################\n")

        print("1 - Consultar host")
        print("2 - Sair")

        op = input("\nEscolha: ")

        if op == "1":
            consultar_host()
            input("\nEnter para continuar...")

        elif op == "2":
            break

menu()
