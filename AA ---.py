import json

# Seu cardápio
CARDAPIO = [
    {'id': 1, 'nome': 'Cappuccino Cremoso', 'preco': 8.50, 'descricao': 'Café, leite vaporizado e uma camada generosa de espuma.'},
    {'id': 2, 'nome': 'Biscoito Amanteigado', 'preco': 4.00, 'descricao': 'Biscoito crocante e delicioso, perfeito para acompanhar seu café.'},
    {'id': 3, 'nome': 'Torta de Limão', 'preco': 12.00, 'descricao': 'Torta refrescante com recheio cremoso de limão e merengue tostado.'},
    {'id': 4, 'nome': 'Chá Gelado de Pêssego', 'preco': 7.00, 'descricao': 'Chá preto gelado com um toque doce e frutado de pêssego.'},
    {'id': 5, 'nome': 'Sanduíche Natural', 'preco': 15.00, 'descricao': 'Pão integral com peito de peru, queijo branco, alface e tomate.'},
    {'id': 6, 'nome': 'Brigadeiro Gourmet', 'preco': 5.50, 'descricao': 'Doce tradicional brasileiro com chocolate nobre e granulado belga.'}
]

# Listas de pedidos
PEDIDOS = []
# Contador para a ID dos pedidos
PROXIMA_ID_PEDIDO = 1

# Mostra todas as opções para o cliente escolher
def exibir_menu_principal():
    print("\n" + "="*20)
    print("--- Seja Bem-vindo(a) ao Coffee Shops Tia rosa ---")
    print("="*20)
    print("1. Ver Cardápio")
    print("2. Fazer Novo Pedido")
    print("3. Gerenciar Produtos (Adicionar)")
    print("4. Visualizar Pedidos feitos")
    print("5. Sair do Sistema")
    print("="*20)

#Mostra a lista de produtos disponiveis com preços e descrição
def ver_cardapio():
    print("\n--- Cardápio ---")
    print("-" * 30)
    if not CARDAPIO:
        print("O cardápio está vazio no momento.")
        return

    for produto in CARDAPIO:
        print("ID:", produto['id'])
        print("Nome:", produto['nome'])
        print("Preço: R$", produto['preco'])
        print("Descrição:", produto['descricao'])
        print("-" * 20)

# o 'While True' faz com que a mesma pergunta se repita até o clinete digitar '0'
def fazer_pedido():
    print("Vamos começar um novo pedido!")
    while True:
        print("\nDigite o ID de um produto para adicionar.")
        print("Digite 0 para finalizar o pedido.")
        entrada = input("Sua escolha: ")
        if entrada == '0':
            print("Pedido finalizado.")
            break
        print("Você escolheu a opção:", entrada)

# Está função permite que o usuário adicione um novo produto ao sistema
def adicionar_produto():
    print("\n--- ADICIONAR NOVO PRODUTO ---")
    nome = input("Digite o nome do produto: ")
    try:
        preco = float(input("Digite o preço: "))
    except ValueError:
        print("Preço inválido. Tente novamente.")
        return
    descricao = input("Digite uma descrição (opcional): ")
    novo_id = len(CARDAPIO) + 1
    novo_produto = {
        'id': novo_id,
        'nome': nome,
        'preco': preco,
        'descricao': descricao
    }
    CARDAPIO.append(novo_produto)
    print("Produto", nome, "adicionado com sucesso ao cardápio!")

# Mostra as informações dos pedidos e se a lista esiver vazia, ele avisa o cliente
def visualizar_pedidos_registrados():
    print("\n--- VISUALIZAR PEDIDOS FEITOS ---")
    if len(PEDIDOS) == 0:
        print("Nenhum pedido foi registrado ainda.")
        return
    for pedido in PEDIDOS:
        print("-" * 40)
        print("ID Pedido:", pedido['id_pedido'])
        print("Cliente:", pedido['cliente'])
        print("Total: R$", pedido['total'])
    print("-" * 40)

# Serve para salvar os dados, para nao perder informações quando o sistema for fevhado
def salvar_dados():
    dados_a_salvar = {
        'cardapio': CARDAPIO,
        'pedidos': PEDIDOS,
        'proxima_id_pedido': PROXIMA_ID_PEDIDO
    }
    try:
        with open('dados.json', 'w') as arquivo:
            json.dump(dados_a_salvar, arquivo, indent=4)
        print("\nDados salvos com sucesso!")
    except Exception as e:
        print("Erro ao salvar os dados:", e)

# Carrega os dados para as variaveis
def carregar_dados():
    global CARDAPIO, PEDIDOS, PROXIMA_ID_PEDIDO
    try:
        with open('dados.json', 'r') as arquivo:
            dados_carregados = json.load(arquivo)
            CARDAPIO = dados_carregados['cardapio']
            PEDIDOS = dados_carregados['pedidos']
            PROXIMA_ID_PEDIDO = dados_carregados['proxima_id_pedido']
        print("Dados carregados com sucesso!")
    except FileNotFoundError:
        print("Arquivo de dados não encontrado, iniciando com dados padrão.")
    except Exception as e:
        print("Erro ao carregar os dados:", e)

def main():
    print("Iniciando o sistema Coffee Shops Tia Rosa...")
    carregar_dados()

    while True:
        exibir_menu_principal()
        opcao = input("Digite o número da opção desejada: ").strip()

        if opcao == '1':
            ver_cardapio()
        elif opcao == '2':
            fazer_pedido()
        elif opcao == '3':
            adicionar_produto()
        elif opcao == '4':
            visualizar_pedidos_registrados()
        elif opcao == '5':
            print("Saindo do Sistema Tia Rosa. Volte sempre!")
            salvar_dados()
            break
        else:
            print("Opção inválida. Tente novamente.")

# Chama a função principal para iniciar o programa
main()