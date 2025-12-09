

login_salvo = "admin_ti"
senha_salva = "Sistema@123"

print("=== ATIVIDADE 1: Sistema de Validação de Login ===\n")
login_digitado = input("Login: ")
senha_digitada = input("Senha: ")
print()

if login_digitado == login_salvo and senha_digitada == senha_salva:
    print("✓ Acesso Concedido. Bem-vindo ao Painel de Controle.")
elif login_digitado == "guest" or senha_digitada == "123456":
    print("✗ Acesso Negado: Credenciais de baixo risco ou padrão de segurança.")
else:
    print("✗ Erro de Acesso: Login ou Senha inválidos.")

print("\n" + "="*50 + "\n")


chamado = {
    "equipamento": "Servidor Principal",
    "tempo_parado_horas": 5,
    "setor": "Financeiro",
    "status": "aberto"
}

print("=== ATIVIDADE 2: Classificador de Chamados ===\n")

if chamado["equipamento"] == "Servidor Principal" or chamado["tempo_parado_horas"] > 4:
    prioridade = "P1 - Crítica"
elif chamado["setor"] == "Financeiro" and chamado["tempo_parado_horas"] > 1:
    prioridade = "P2 - Alta"
else:
    prioridade = "P3 - Normal"

print(f"Equipamento: {chamado['equipamento']}")
print(f"Prioridade: {prioridade}")

print("\n" + "="*50 + "\n")



softwares_criticos = ["ERP", "Banco de Dados SQL", "Firewall"]

print("=== ATIVIDADE 3: Validador de Inventário ===\n")
software_novo = input("Digite o nome do software a ser instalado: ")
print()

if software_novo in softwares_criticos:
    print(f"Erro: O software '{software_novo}' ja esta instalado no inventario.")
else:
    softwares_criticos.append(software_novo)
    print(f"Software '{software_novo}' adicionado com sucesso!")
    print(f"Inventario atualizado: {softwares_criticos}")
