def mostrar_menu():
    print("""
==== MENU BANCO ====
[1] Depositar
[2] Sacar
[3] Ver Extrato
[0] Sair
""")

def realizar_deposito(saldo, extrato):
    valor = float(input("Valor do depósito: R$ "))
    if valor > 0:
        saldo += valor
        extrato.append(f"Depósito: R$ {valor:.2f}")
        print("Depósito realizado com sucesso!")
    else:
        print("Valor inválido para depósito.")
    return saldo, extrato

def realizar_saque(saldo, extrato, saques_realizados, limite_saques, limite_valor):
    if saques_realizados >= limite_saques:
        print("Limite diário de saques atingido.")
        return saldo, extrato, saques_realizados

    valor = float(input("Valor do saque: R$ "))
    if valor <= 0:
        print("Valor inválido.")
    elif valor > saldo:
        print("Saldo insuficiente.")
    elif valor > limite_valor:
        print(f"O valor excede o limite de R$ {limite_valor}.")
    else:
        saldo -= valor
        extrato.append(f"Saque: R$ {valor:.2f}")
        saques_realizados += 1
        print("Saque realizado com sucesso.")
    return saldo, extrato, saques_realizados

def exibir_extrato(saldo, extrato):
    print("\n====== EXTRATO ======")
    if not extrato:
        print("Nenhuma movimentação registrada.")
    else:
        for operacao in extrato:
            print(operacao)
    print(f"Saldo atual: R$ {saldo:.2f}")
    print("=====================\n")

def main():
    saldo = 0
    extrato = []
    saques_realizados = 0
    LIMITE_SAQUES = 3
    LIMITE_VALOR_SAQUE = 500

    while True:
        mostrar_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            saldo, extrato = realizar_deposito(saldo, extrato)
        elif escolha == "2":
            saldo, extrato, saques_realizados = realizar_saque(
                saldo, extrato, saques_realizados, LIMITE_SAQUES, LIMITE_VALOR_SAQUE
            )
        elif escolha == "3":
            exibir_extrato(saldo, extrato)
        elif escolha == "0":
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()

        