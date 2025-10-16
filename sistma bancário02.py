menu_inicial = """
Você já é um usuário? (s/n)
=> """

menu_usuario = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
usuarios = []
contas = []
usuario_atual = None

def validar_cpf(cpf):
    # Remove qualquer caractere que não seja dígito
    cpf = ''.join(filter(str.isdigit, cpf))
    
    # Verifica se o CPF tem 11 dígitos
    if len(cpf) != 11:
        return False
    
    # Verifica se todos os dígitos são iguais (caso inválido)
    if cpf == cpf[0] * 11:
        return False
    
    # Validação dos dígitos verificadores
    for i in range(9, 1, -1):
        soma = sum(int(cpf[j]) * i for j in range(9))
        resto = (soma * 10) % 11
        if resto == 10:
            resto = 0
        if resto != int(cpf[9]):
            return False
    
    for i in range(10, 2, -1):
        soma = sum(int(cpf[j]) * i for j in range(10))
        resto = (soma * 10) % 11
        if resto == 10:
            resto = 0
        if resto != int(cpf[10]):
            return False
    
    return True

def depositar(saldo, extrato, /):
    valor = float(input("Digite o valor do depósito R$"))
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido")
    return saldo, extrato

def sacar(saldo, limite, extrato, numero_saques, LIMITE_SAQUES, /):
    valor = float(input("Digite o valor do saque R$"))
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= LIMITE_SAQUES

    if excedeu_saldo:
        print("Operação falhou! Saldo insuficiente")
    elif excedeu_limite:
        print("Operação falhou! Limite excedido")
    elif excedeu_saques:
        print("Operação falhou! Limite de saques excedido")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
    return saldo, extrato, numero_saques

def exibir_extrato(saldo, extrato, /):
    print(f"\n ========== EXTRATO ==========")
    print(f"Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo atual: R$ {saldo:.2f}\n")
    print(" =============================\n")

def criar_usuario(usuarios, /):
    cpf = input("Digite o CPF (somente números): ")
    if not validar_cpf(cpf):
        print("CPF inválido! Verifique os dígitos e tente novamente.")
        return
    if any(usuario["cpf"] == cpf for usuario in usuarios):
        print("Usuário já cadastrado com este CPF!")
        return
    nome = input("Digite o nome completo: ")
    data_nascimento = input("Digite a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Digite o endereço (logradouro, nro - bairro - cidade/estado): ")
    usuario = {"cpf": cpf, "nome": nome, "data_nascimento": data_nascimento, "endereco": endereco}
    usuarios.append(usuario)
    print("Usuário criado com sucesso!")
    return usuario

def criar_conta_corrente(usuarios, contas, /):
    cpf = input("Digite o CPF do usuário: ")
    usuario = next((u for u in usuarios if u["cpf"] == cpf), None)
    if not usuario:
        print("Usuário não encontrado!")
        return
    numero_conta = len(contas) + 1
    conta = {"numero_conta": numero_conta, "usuario": usuario, "saldo": 0, "extrato": "", "numero_saques": 0}
    contas.append(conta)
    print(f"Conta corrente {numero_conta} criada com sucesso para o usuário {usuario['nome']}!")
    return conta

# Verificação inicial
while usuario_atual is None:
    opcao_inicial = input(menu_inicial)
    if opcao_inicial.lower() == "n":
        usuario_atual = criar_usuario(usuarios)
        if usuario_atual:
            conta_atual = criar_conta_corrente(usuarios, contas)
            saldo = conta_atual["saldo"]
            extrato = conta_atual["extrato"]
            numero_saques = conta_atual["numero_saques"]
    elif opcao_inicial.lower() == "s":
        cpf = input("Digite o CPF para login: ")
        usuario_atual = next((u for u in usuarios if u["cpf"] == cpf), None)
        if usuario_atual:
            conta_atual = next((c for c in contas if c["usuario"]["cpf"] == cpf), None)
            if conta_atual:
                saldo = conta_atual["saldo"]
                extrato = conta_atual["extrato"]
                numero_saques = conta_atual["numero_saques"]
            else:
                print("Conta não encontrada para este usuário!")
                usuario_atual = None
        else:
            print("Usuário não encontrado!")
    else:
        print("Opção inválida! Digite 's' para sim ou 'n' para não.")

# Menu principal após login
while usuario_atual:
    opcao = input(menu_usuario)

    if opcao == "d":
        saldo, extrato = depositar(saldo, extrato)
        conta_atual["saldo"] = saldo
        conta_atual["extrato"] = extrato

    elif opcao == "s":
        saldo, extrato, numero_saques = sacar(saldo, limite, extrato, numero_saques, LIMITE_SAQUES)
        conta_atual["saldo"] = saldo
        conta_atual["extrato"] = extrato
        conta_atual["numero_saques"] = numero_saques

    elif opcao == "e":
        exibir_extrato(saldo, extrato)

    elif opcao == "q":
        print("Saindo...")
        break

    else:
        print("Operação Inválida, por favor selecione novamente a operação desejada")