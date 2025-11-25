import socket

def menu():
    print("\n===== Sistema BitUESC (Distribuído) =====")
    print("1 - Criar conta")
    print("2 - Consultar saldo")
    print("3 - Depositar")
    print("4 - Sacar")
    print("5 - Transferir")
    print("9 - Trocar de servidor")
    print("0 - Sair")
    return input("Escolha uma opção: ")

def escolher_servidor():
    print("\n=== Escolha o servidor ===")
    print("1 - Node A (localhost:6001)")
    print("2 - Node B (localhost:6002)")
    print("3 - Node C (localhost:6003)")
    print("4 - Node D (localhost:6004)")
    print("5 - Customizado")
    
    opcao = input("Escolha: ")

    default_host = "127.0.0.1"

    if opcao == "1":
        return default_host, 6001
    elif opcao == "2":
        return default_host, 6002
    elif opcao == "3":
        return default_host, 6003
    elif opcao == "4":
        return default_host, 6004
    elif opcao == "5":
        host = input("Digite o host: ")
        porta = int(input("Digite a porta bancária: "))
        return host, porta
    else:
        print("Opção inválida. Voltando ao Node A...")
        return default_host, 6001

def enviar_mensagem(host, porta, msg):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
            cliente.settimeout(5)
            cliente.connect((host, porta))
            cliente.send(msg.encode())
            return cliente.recv(1024).decode()

    except ConnectionRefusedError:
        return f"⚠️  Não foi possível conectar ao servidor {host}:{porta} (offline?)"
    except socket.timeout:
        return f"⚠️  Tempo de conexão esgotado (timeout)."
    except Exception as e:
        return f"⚠️  Erro inesperado: {e}"

def cliente():
    host, porta = escolher_servidor()
    print(f"\n✓ Conectado ao servidor {host}:{porta}")

    while True:
        opcao = menu()

        if opcao == "1":
            numero = input("Número da nova conta: ")
            msg = f"CRIAR_CONTA;{numero}"

        elif opcao == "2":
            numero = input("Número da conta: ")
            msg = f"CONSULTAR_SALDO;{numero}"

        elif opcao in ["3", "4"]:
            numero = input("Número da conta: ")
            try:
                valor = float(input("Valor: "))
            except ValueError:
                print("⚠️  Valor inválido.")
                continue

            if opcao == "3":
                msg = f"DEPOSITAR;{numero};{valor}"
            else:
                msg = f"SACAR;{numero};{valor}"

        elif opcao == "5":
            origem = input("Conta de origem: ")
            destino = input("Conta de destino: ")
            try:
                valor = float(input("Valor: "))
            except ValueError:
                print("⚠️  Valor inválido.")
                continue
            msg = f"TRANSFERIR;{origem};{destino};{valor}"

        elif opcao == "9":
            host, porta = escolher_servidor()
            print(f"\n✓ Agora conectado ao servidor {host}:{porta}")
            continue

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("⚠️  Opção inválida!")
            continue

        resposta = enviar_mensagem(host, porta, msg)
        print(f"\n[Servidor {host}:{porta}] → {resposta}")

if __name__ == "__main__":
    cliente()
