def main():
    menu = """

    [u] Criar Usuário
    [c] Criar Conta Corrente
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair

    => """

    usuarios = []
    contas = []
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    LIMITE_SAQUES = 3
    
    while True:

        opcao = input(menu)

        if opcao == 'u':
            criar_usuario(usuarios)

        elif opcao == 'c':
            criar_conta_corrente(contas, usuarios)

        elif opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = deposito(saldo, valor, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato, numero_saques = saque(saldo=saldo, valor=valor, limite=limite, extrato=extrato, numero_saques=numero_saques, LIMITE_SAQUES=LIMITE_SAQUES)
            
        elif opcao == "e":
            mostrar_extrato(saldo, extrato=extrato)

        elif opcao == "q":
            return

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")


def criar_usuario(usuarios):
    cpf = input("CPF (somente números): ")
      
    cpfs = []
    for pessoa in usuarios:
        cpfs.append(pessoa["CPF"])
    
    if cpf in cpfs:
        print("Operação Falhou! Este CPF já foi cadastrado!")
    
    else:
        nome = input("Informe seu nome: ")
        data_de_nascimento = input("data de nascimento: ") 
        endereco = input("endereço (logradouro, nº - bairro - cidade/sigla estado): ")

        usuario = {
            "Nome": nome,
            "Data de nascimento": data_de_nascimento,
            "CPF": cpf,
            "Endereço": endereco,
        } 

        usuarios.append(usuario)


def criar_conta_corrente(contas, usuarios):
    cpf = input("Informe seu CPF: ")

    cpfs = []
    for pessoa in usuarios:
        cpfs.append(pessoa["CPF"])

    if cpf in cpfs: 
        conta_corrente = {
            "agência": "0001",
            "nº_da_conta": len(contas) + 1,
            "cpf_usuário": cpf,
        }

        contas.append(conta_corrente)
        print("Conta Corrente criada com sucesso!")
        print(contas)

    else:
        print("Operação Falhou! Usuário ainda não foi cadastrado.")


def deposito(saldo, valor, extrato):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        
    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato


def saque(saldo, valor, limite, extrato, numero_saques, LIMITE_SAQUES):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= LIMITE_SAQUES

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        return "Operação falhou! O valor informado é inválido."

    return saldo, extrato, numero_saques


def mostrar_extrato(saldo, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


main()

