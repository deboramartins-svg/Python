# 1. Criei as variáveis (espaços na memória para guardar dados)
idade_minima = 18
lista_convidados = ["Ana", "Bruno", "Carla", "Daniel"]

print("--- Sistema de Entrada ---")

# 2. Entrada de dados (o que o usuário digita)
nome_usuario = input("Digite seu nome: ")
idade_usuario = int(input("Digite sua idade: ")) # Convertemos para número inteiro

# 3. A Lógica (Condicionais)
# Verifica se o nome está na lista E se a idade é suficiente
if nome_usuario in lista_convidados and idade_usuario >= idade_minima:
    print(f"Bem-vindo(a), {nome_usuario}! Acesso liberado.")
    
elif nome_usuario not in lista_convidados:
    print("Sinto muito, seu nome não consta na lista de convidados.")
    
else:
    print("Acesso negado: você precisa ter pelo menos 18 anos.")