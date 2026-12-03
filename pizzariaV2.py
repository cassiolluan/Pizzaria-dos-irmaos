import sqlite3
from decimal import Decimal, InvalidOperation
from datetime import datetime

DB = "pizzaria.db"
TAXA_ENTREGA = Decimal("9.00")


# ==================================================
# 1. BANCO DE DADOS
# ==================================================

def conectar():
    conn = sqlite3.connect(DB)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def adicionar_coluna(conn, tabela, coluna, definicao):
    colunas = [
        item[1] for item in
        conn.execute(f"PRAGMA table_info({tabela})").fetchall()
    ]

    if coluna not in colunas:
        conn.execute(
            f"ALTER TABLE {tabela} ADD COLUMN {coluna} {definicao}"
        )


def criar_tabelas():

    with conectar() as conn:

        conn.executescript("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            tamanho TEXT NOT NULL DEFAULT 'U',
            preco REAL NOT NULL,
            UNIQUE(nome, tamanho)
        );

        CREATE TABLE IF NOT EXISTS mesas (
            numero INTEGER PRIMARY KEY,
            status TEXT NOT NULL DEFAULT 'Disponivel'
        );

        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            tipo TEXT NOT NULL,
            mesa_id INTEGER,
            endereco TEXT,
            taxa_entrega REAL DEFAULT 0,
            status TEXT DEFAULT 'aberto',
            pagamento TEXT,
            valor_pago REAL DEFAULT 0,
            pago INTEGER DEFAULT 0,
            valor_total REAL DEFAULT 0,
            valor_recebido REAL DEFAULT 0,
            troco REAL DEFAULT 0,
            caixa_id INTEGER,
            saiu_entrega INTEGER DEFAULT 0,
            FOREIGN KEY(mesa_id) REFERENCES mesas(numero)
        );

        CREATE TABLE IF NOT EXISTS itens_pedido (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pedido_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            nome_produto TEXT DEFAULT '',
            quantidade INTEGER NOT NULL,
            preco_unitario REAL NOT NULL,
            UNIQUE(pedido_id, produto_id),
            FOREIGN KEY(pedido_id) REFERENCES pedidos(id),
            FOREIGN KEY(produto_id) REFERENCES produtos(id)
        );

        CREATE TABLE IF NOT EXISTS entregas (
            pedido_id INTEGER PRIMARY KEY,
            FOREIGN KEY(pedido_id) REFERENCES pedidos(id)
        );

        CREATE TABLE IF NOT EXISTS caixas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            abertura TEXT NOT NULL,
            fechamento TEXT,
            valor_inicial REAL NOT NULL,
            valor_final REAL,
            total_vendas REAL DEFAULT 0,
            total_dinheiro REAL DEFAULT 0,
            total_pix REAL DEFAULT 0,
            total_cartao REAL DEFAULT 0,
            quantidade_pedidos INTEGER DEFAULT 0,
            diferenca REAL DEFAULT 0,
            status TEXT DEFAULT 'aberto'
        );

        CREATE TABLE IF NOT EXISTS movimentacoes_caixa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            caixa_id INTEGER NOT NULL,
            tipo TEXT NOT NULL,
            valor REAL NOT NULL,
            descricao TEXT,
            data TEXT NOT NULL,
            FOREIGN KEY(caixa_id) REFERENCES caixas(id)
        );

        -- Cortesias ficam separadas dos itens pagos para não alterar o total.
        CREATE TABLE IF NOT EXISTS cortesias_pedido (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pedido_id INTEGER NOT NULL,
            produto TEXT NOT NULL,
            data TEXT NOT NULL,
            FOREIGN KEY(pedido_id) REFERENCES pedidos(id)
        );

        CREATE TABLE IF NOT EXISTS estornos_pedido (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pedido_id INTEGER NOT NULL UNIQUE,
            caixa_id INTEGER,
            valor REAL NOT NULL,
            pagamento TEXT NOT NULL,
            descricao TEXT,
            data TEXT NOT NULL,
            FOREIGN KEY(pedido_id) REFERENCES pedidos(id),
            FOREIGN KEY(caixa_id) REFERENCES caixas(id)
        );
        """)

        # Compatibilidade com bancos de versões anteriores
        colunas_pedidos = [
            ("mesa_id", "INTEGER"),
            ("pagamento", "TEXT"),
            ("valor_pago", "REAL DEFAULT 0"),
            ("pago", "INTEGER DEFAULT 0"),
            ("valor_total", "REAL DEFAULT 0"),
            ("valor_recebido", "REAL DEFAULT 0"),
            ("troco", "REAL DEFAULT 0"),
            ("caixa_id", "INTEGER"),
            ("saiu_entrega", "INTEGER DEFAULT 0")
        ]

        for coluna, definicao in colunas_pedidos:
            adicionar_coluna(conn, "pedidos", coluna, definicao)

        adicionar_coluna(
            conn, "itens_pedido", "nome_produto", "TEXT DEFAULT ''"
        )

        # Recuperar nomes de itens de bancos antigos
        conn.execute("""
            UPDATE itens_pedido
            SET nome_produto = (
                SELECT p.nome ||
                CASE WHEN p.tamanho = 'U'
                     THEN ''
                     ELSE ' (' || p.tamanho || ')'
                END
                FROM produtos p
                WHERE p.id = itens_pedido.produto_id
            )
            WHERE nome_produto IS NULL OR nome_produto = ''
        """)

        # Criar as dez mesas
        for numero in range(1, 11):
            conn.execute("""
                INSERT OR IGNORE INTO mesas (numero, status)
                VALUES (?, 'Disponivel')
            """, (numero,))

        # Cardápio inicial
        quantidade = conn.execute(
            "SELECT COUNT(*) FROM produtos"
        ).fetchone()[0]

        if quantidade == 0:

            produtos = [
                ("Pizza de Calabresa", "pizza", "P", 34),
                ("Pizza de Calabresa", "pizza", "M", 44),
                ("Pizza de Calabresa", "pizza", "G", 54),

                ("Pizza de Frango", "pizza", "P", 36),
                ("Pizza de Frango", "pizza", "M", 46),
                ("Pizza de Frango", "pizza", "G", 56),

                ("Pizza de Mussarela", "pizza", "P", 32),
                ("Pizza de Mussarela", "pizza", "M", 42),
                ("Pizza de Mussarela", "pizza", "G", 52),

                ("Pizza Portuguesa", "pizza", "P", 36),
                ("Pizza Portuguesa", "pizza", "M", 46),
                ("Pizza Portuguesa", "pizza", "G", 56),

                ("Pizza de Chocolate", "pizza", "P", 38),
                ("Pizza de Chocolate", "pizza", "M", 48),
                ("Pizza de Chocolate", "pizza", "G", 58),

                ("Mousse de Maracujá", "sobremesa", "U", 10),
                ("Torta de Limão", "sobremesa", "U", 14),
                ("Bolo de Chocolate", "sobremesa", "U", 12),
                ("Bolo de Pote", "sobremesa", "U", 12),

                ("Refrigerante", "bebida", "U", 8),
                ("Suco", "bebida", "U", 7),
                ("Água", "bebida", "U", 4)
            ]

            conn.executemany("""
                INSERT INTO produtos
                (nome, categoria, tamanho, preco)
                VALUES (?, ?, ?, ?)
            """, produtos)


# ==================================================
# 2. FUNÇÕES AUXILIARES
# ==================================================

def normalizar(texto):
    return " ".join(texto.casefold().split())


def dinheiro(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def ler_inteiro(mensagem, minimo=1, maximo=1000000):

    while True:
        entrada = input(mensagem).strip()

        try:
            numero = int(entrada)

            if minimo <= numero <= maximo:
                return numero

            print(f"Digite um número entre {minimo} e {maximo}.")

        except ValueError:
            print("Digite somente números inteiros!")


def ler_texto(mensagem):

    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("Esse campo não pode ficar vazio!")


def ler_opcao(mensagem, opcoes):
    # Mantém o usuário no fluxo atual até escolher uma opção válida.
    while True:
        opcao = input(mensagem).strip()
        if opcao in opcoes:
            return opcao
        print("Opção inválida! Tente novamente.")


def ler_sim_nao(mensagem):
    while True:
        resposta = input(mensagem).strip().casefold()
        if resposta in ("s", "n"):
            return resposta
        print("Digite S para sim ou N para não.")


def formatar_status(status):
    # Os valores internos continuam padronizados para o banco de dados.
    nomes = {
        "aberto": "Aberto",
        "em_preparo": "Em preparo",
        "pronto": "Pronto",
        "entregue": "Entregue",
        "finalizado": "Finalizado",
        "cancelado": "Cancelado",
    }
    return nomes.get(status, str(status).replace("_", " ").capitalize())


def ler_dinheiro(mensagem):

    while True:
        entrada = input(mensagem).strip().replace(",", ".")

        try:
            valor = Decimal(entrada)

            if valor.is_finite() and valor >= 0:
                return valor

            print("Digite um valor válido.")

        except InvalidOperation:
            print("Valor inválido! Exemplo: 50,00")


def caixa_aberto():

    with conectar() as conn:
        return conn.execute("""
            SELECT id, valor_inicial, abertura
            FROM caixas
            WHERE status = 'aberto'
            ORDER BY id DESC
            LIMIT 1
        """).fetchone()


def exigir_caixa():

    if caixa_aberto() is None:
        print("\nNão existe caixa aberto!")
        print("Abra o caixa antes de realizar pagamentos.")
        return False

    return True


# ==================================================
# 3. SISTEMA DE CAIXA
# ==================================================

def abrir_caixa():

    if caixa_aberto():
        print("\nJá existe um caixa aberto!")
        return

    print("\n========== ABERTURA DE CAIXA ==========")

    inicial = ler_dinheiro(
        "Dinheiro inicial do caixa: R$ "
    )

    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with conectar() as conn:
        conn.execute("""
            INSERT INTO caixas (abertura, valor_inicial)
            VALUES (?, ?)
        """, (agora, float(inicial)))

    print("\nCaixa aberto com sucesso!")
    print(f"Valor inicial: {dinheiro(inicial)}")


def calcular_resumo_caixa(caixa_id):

    with conectar() as conn:

        resultado = conn.execute("""
            SELECT
                COALESCE(SUM(valor_total), 0),

                COALESCE(SUM(CASE
                    WHEN pagamento = 'Dinheiro'
                    THEN valor_total ELSE 0 END), 0),

                COALESCE(SUM(CASE
                    WHEN pagamento = 'Pix'
                    THEN valor_total ELSE 0 END), 0),

                COALESCE(SUM(CASE
                    WHEN pagamento = 'Cartão'
                    THEN valor_total ELSE 0 END), 0),

                COUNT(CASE WHEN NOT EXISTS (
                    SELECT 1 FROM estornos_pedido e
                    WHERE e.pedido_id = pedidos.id
                ) THEN 1 END)

            FROM pedidos
            WHERE caixa_id = ? AND pago = 1
        """, (caixa_id,)).fetchone()

        estornos = conn.execute("""
            SELECT
                COALESCE(SUM(CASE WHEN pagamento = 'Dinheiro' THEN valor ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN pagamento = 'Pix' THEN valor ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN pagamento = 'Cartão' THEN valor ELSE 0 END), 0),
                COALESCE(SUM(valor), 0)
            FROM estornos_pedido
            WHERE caixa_id = ?
        """, (caixa_id,)).fetchone()

        movimentacoes = conn.execute("""
            SELECT
                COALESCE(SUM(CASE
                    WHEN tipo = 'Entrada' THEN valor ELSE 0 END), 0),

                COALESCE(SUM(CASE
                    WHEN tipo = 'Retirada' THEN valor ELSE 0 END), 0)

            FROM movimentacoes_caixa
            WHERE caixa_id = ?
        """, (caixa_id,)).fetchone()

    total, dinheiro_vendas, pix, cartao, quantidade = resultado
    estorno_dinheiro, estorno_pix, estorno_cartao, estorno_total = estornos
    entradas, retiradas = movimentacoes

    dinheiro_vendas = max(Decimal("0"), Decimal(str(dinheiro_vendas)) - Decimal(str(estorno_dinheiro)))
    pix = max(Decimal("0"), Decimal(str(pix)) - Decimal(str(estorno_pix)))
    cartao = max(Decimal("0"), Decimal(str(cartao)) - Decimal(str(estorno_cartao)))
    total = max(Decimal("0"), Decimal(str(total)) - Decimal(str(estorno_total)))

    return (
        total,
        dinheiro_vendas,
        pix,
        cartao,
        quantidade,
        Decimal(str(entradas)),
        Decimal(str(retiradas))
    )


def calcular_dinheiro_fisico(caixa_id, valor_inicial, entradas, retiradas):
    # Considera o dinheiro efetivamente retido, já descontando trocos pagos.
    with conectar() as conn:
        recebido = conn.execute("""
            SELECT COALESCE(SUM(
                CASE
                    WHEN valor_recebido > 0 THEN valor_recebido - troco
                    ELSE valor_total
                END
            ), 0)
            FROM pedidos
            WHERE caixa_id = ? AND pago = 1 AND pagamento = 'Dinheiro'
        """, (caixa_id,)).fetchone()[0]

        estornado_dinheiro = conn.execute("""
            SELECT COALESCE(SUM(valor), 0)
            FROM estornos_pedido
            WHERE caixa_id = ? AND pagamento = 'Dinheiro'
        """, (caixa_id,)).fetchone()[0]

    return (
        Decimal(str(valor_inicial))
        + Decimal(str(recebido))
        - Decimal(str(estornado_dinheiro))
        + entradas
        - retiradas
    )


def registrar_cortesia(pedido_id, produto):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with conectar() as conn:
        conn.execute("""
            INSERT INTO cortesias_pedido (pedido_id, produto, data)
            VALUES (?, ?, ?)
        """, (pedido_id, produto, agora))
    print(f"Cortesia registrada: {produto}!")


def resolver_falta_troco(troco):
    # A cortesia substitui o troco quando o caixa não tem dinheiro físico disponível.
    if troco < Decimal("10.00"):
        produto = "Refrigerante"
    else:
        produto = "Pizza de Calabresa"
    print("\nO caixa está sem dinheiro disponível para devolver esse troco.")
    print(f"Como cortesia, o cliente receberá: {produto}.")
    return produto


def mostrar_resumo_caixa():

    caixa = caixa_aberto()

    if not caixa:
        print("\nNão existe caixa aberto!")
        return

    caixa_id, valor_inicial, abertura = caixa

    resumo = calcular_resumo_caixa(caixa_id)

    total, dinheiro_vendas, pix, cartao, qtd, entradas, retiradas = resumo

    inicial = Decimal(str(valor_inicial))

    dinheiro_total = calcular_dinheiro_fisico(
        caixa_id, inicial, entradas, retiradas
    )

    print("\n========== RESUMO DO CAIXA ==========")
    print(f"Caixa: #{caixa_id}")
    print(f"Abertura: {abertura}")

    print("\n---------- VENDAS ----------")
    print(f"Dinheiro: {dinheiro(dinheiro_vendas)}")
    print(f"Pix: {dinheiro(pix)}")
    print(f"Cartão: {dinheiro(cartao)}")
    print(f"Faturamento: {dinheiro(total)}")
    print(f"Pedidos pagos: {qtd}")

    print("\n---------- MOVIMENTAÇÕES ----------")
    print(f"Entradas extras: {dinheiro(entradas)}")
    print(f"Retiradas: {dinheiro(retiradas)}")

    print("\n---------- DINHEIRO FÍSICO ----------")
    print(f"Valor inicial: {dinheiro(inicial)}")
    print(f"Dinheiro total: {dinheiro(dinheiro_total)}")

    print("====================================")


def movimentar_caixa():

    caixa = caixa_aberto()

    if not caixa:
        print("\nAbra o caixa primeiro!")
        return

    print("\n========== MOVIMENTAÇÃO ==========")
    print("1 - Entrada de dinheiro")
    print("2 - Retirada de dinheiro")

    opcao = ler_opcao("Escolha: ", ("1", "2"))
    tipo = "Entrada" if opcao == "1" else "Retirada"

    caixa_id = caixa[0]

    while True:
        valor = ler_dinheiro("Valor: R$ ")
        if valor <= 0:
            print("O valor precisa ser maior que zero!")
            continue

        if tipo == "Retirada":
            resumo = calcular_resumo_caixa(caixa_id)
            dinheiro_total = calcular_dinheiro_fisico(
                caixa_id, caixa[1], resumo[5], resumo[6]
            )
            if valor > dinheiro_total:
                print("Não existe dinheiro suficiente no caixa! Informe outro valor.")
                continue

        break

    descricao = ler_texto("Motivo da movimentação: ")

    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with conectar() as conn:
        conn.execute("""
            INSERT INTO movimentacoes_caixa
            (caixa_id, tipo, valor, descricao, data)
            VALUES (?, ?, ?, ?, ?)
        """, (caixa_id, tipo, float(valor), descricao, agora))

    print(f"\n{tipo} registrada com sucesso!")


def fechar_caixa():

    caixa = caixa_aberto()

    if not caixa:
        print("\nNão existe caixa aberto!")
        return

    caixa_id, valor_inicial, abertura = caixa

    resumo = calcular_resumo_caixa(caixa_id)

    total, dinheiro_vendas, pix, cartao, qtd, entradas, retiradas = resumo

    inicial = Decimal(str(valor_inicial))

    dinheiro_total = calcular_dinheiro_fisico(
        caixa_id, inicial, entradas, retiradas
    )

    print("\n========== FECHAMENTO DE CAIXA ==========")
    print(f"Caixa: #{caixa_id}")
    print(f"Abertura: {abertura}")

    print("\n---------- VENDAS ----------")
    print(f"Pedidos pagos: {qtd}")
    print(f"Dinheiro: {dinheiro(dinheiro_vendas)}")
    print(f"Pix: {dinheiro(pix)}")
    print(f"Cartão: {dinheiro(cartao)}")
    print(f"Faturamento: {dinheiro(total)}")

    print("\n---------- MOVIMENTAÇÕES ----------")
    print(f"Entradas: {dinheiro(entradas)}")
    print(f"Retiradas: {dinheiro(retiradas)}")

    print("\n---------- CONFERÊNCIA ----------")
    print(f"Dinheiro inicial: {dinheiro(inicial)}")
    print(f"Dinheiro total: {dinheiro(dinheiro_total)}")

    contado = ler_dinheiro(
        "\nQuanto dinheiro existe na gaveta? R$ "
    )

    diferenca = contado - dinheiro_total

    print(f"Dinheiro contado: {dinheiro(contado)}")

    if diferenca > 0:
        print(f"Sobra: {dinheiro(diferenca)}")
    elif diferenca < 0:
        print(f"Falta: {dinheiro(abs(diferenca))}")
    else:
        print("Caixa conferido! Sem diferenças.")

    confirmar = ler_sim_nao("\nDeseja fechar o caixa? (S/N): ")

    if confirmar != "s":
        print("Fechamento cancelado.")
        return

    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with conectar() as conn:
        conn.execute("""
            UPDATE caixas
            SET fechamento = ?,
                valor_final = ?,
                total_vendas = ?,
                total_dinheiro = ?,
                total_pix = ?,
                total_cartao = ?,
                quantidade_pedidos = ?,
                diferenca = ?,
                status = 'fechado'
            WHERE id = ?
        """, (
            agora,
            float(contado),
            float(total),
            float(dinheiro_vendas),
            float(pix),
            float(cartao),
            qtd,
            float(diferenca),
            caixa_id
        ))

    print("\nCaixa fechado com sucesso!")
    print("Relatório salvo no banco de dados.")


def historico_caixas():

    with conectar() as conn:
        caixas = conn.execute("""
            SELECT id, abertura, fechamento,
                   valor_inicial, valor_final,
                   total_vendas, total_dinheiro,
                   total_pix, total_cartao,
                   quantidade_pedidos, diferenca, status
            FROM caixas
            ORDER BY id DESC
        """).fetchall()

    print("\n========== HISTÓRICO DE CAIXAS ==========")

    if not caixas:
        print("Nenhum caixa registrado.")
        return

    for c in caixas:

        print("\n----------------------------------")
        print(f"Caixa #{c[0]}")
        print(f"Abertura: {c[1]}")
        print(f"Fechamento: {c[2] or 'Em andamento'}")
        print(f"Status: {c[11]}")
        print(f"Valor inicial: {dinheiro(Decimal(str(c[3])))}")

        if c[4] is not None:
            print(f"Dinheiro contado: {dinheiro(Decimal(str(c[4])))}")
            print(f"Faturamento: {dinheiro(Decimal(str(c[5])))}")
            print(f"Dinheiro: {dinheiro(Decimal(str(c[6])))}")
            print(f"Pix: {dinheiro(Decimal(str(c[7])))}")
            print(f"Cartão: {dinheiro(Decimal(str(c[8])))}")
            print(f"Pedidos pagos: {c[9]}")
            print(f"Diferença: {dinheiro(Decimal(str(c[10])))}")

    print("----------------------------------------")


def menu_caixa():

    while True:

        print("\n========== SISTEMA DE CAIXA ==========")
        print("1 - Abrir caixa")
        print("2 - Ver resumo do caixa")
        print("3 - Registrar entrada ou retirada")
        print("4 - Fechar caixa")
        print("5 - Histórico de caixas")
        print("0 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            abrir_caixa()
        elif opcao == "2":
            mostrar_resumo_caixa()
        elif opcao == "3":
            movimentar_caixa()
        elif opcao == "4":
            fechar_caixa()
        elif opcao == "5":
            historico_caixas()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")


# ==================================================
# 4. CARDÁPIO E PRODUTOS
# ==================================================

def mostrar_cardapio():

    categorias = {
        "pizza": "PIZZAS",
        "sobremesa": "SOBREMESAS",
        "bebida": "BEBIDAS"
    }

    with conectar() as conn:

        for categoria, titulo in categorias.items():

            produtos = conn.execute("""
                SELECT id, nome, tamanho, preco
                FROM produtos
                WHERE categoria = ?
                ORDER BY id
            """, (categoria,)).fetchall()

            print(f"\n========== {titulo} ==========")

            for id_, nome, tamanho, preco in produtos:

                nome_completo = (
                    nome if tamanho == "U"
                    else f"{nome} ({tamanho})"
                )

                print(
                    f"{id_} - {nome_completo}: "
                    f"{dinheiro(Decimal(str(preco)))}"
                )


def selecionar_produto():

    mostrar_cardapio()

    escolha = normalizar(
        input("\nDigite o nome completo do produto: ")
    )

    with conectar() as conn:
        produtos = conn.execute("""
            SELECT id, nome, tamanho, preco
            FROM produtos
        """).fetchall()

    for produto in produtos:

        id_, nome, tamanho, preco = produto

        nome_completo = (
            nome if tamanho == "U"
            else f"{nome} ({tamanho})"
        )

        if normalizar(nome_completo) == escolha:
            return produto

    print("\nProduto não encontrado!")
    print("Para pizzas com tamanhos, informe também o tamanho.")
    print("Exemplo: Pizza de Frango (M)")

    return None


# ==================================================
# 5. SISTEMA DE MESAS
# ==================================================

def mostrar_mesas():

    with conectar() as conn:
        mesas = conn.execute("""
            SELECT numero, status
            FROM mesas
            ORDER BY numero
        """).fetchall()

    print("\n========== MESAS DA PIZZARIA ==========")

    for numero, status in mesas:
        print(f"Mesa {numero}: {status}")

    print("=======================================")


def ocupar_mesa():

    mostrar_mesas()

    numero = ler_inteiro("Número da mesa: ", 1, 10)

    with conectar() as conn:

        status = conn.execute("""
            SELECT status FROM mesas WHERE numero = ?
        """, (numero,)).fetchone()[0]

        if status != "Disponivel":
            print("Mesa indisponível!")
            return

        conn.execute("""
            UPDATE mesas SET status = 'Ocupada'
            WHERE numero = ?
        """, (numero,))

    print(f"Mesa {numero} ocupada!")


def reservar_mesa():

    mostrar_mesas()

    numero = ler_inteiro("Número da mesa: ", 1, 10)

    with conectar() as conn:

        status = conn.execute("""
            SELECT status FROM mesas WHERE numero = ?
        """, (numero,)).fetchone()[0]

        if status != "Disponivel":
            print("Mesa indisponível!")
            return

        conn.execute("""
            UPDATE mesas SET status = 'Reservada'
            WHERE numero = ?
        """, (numero,))

    print(f"Mesa {numero} reservada!")


def liberar_mesa():

    numero = ler_inteiro("Número da mesa: ", 1, 10)

    with conectar() as conn:

        status = conn.execute("""
            SELECT status FROM mesas WHERE numero = ?
        """, (numero,)).fetchone()[0]

        if status == "Disponivel":
            print("Mesa já está disponível!")
            return

        pedido = conn.execute("""
            SELECT id FROM pedidos
            WHERE mesa_id = ?
            AND status NOT IN ('entregue', 'finalizado', 'cancelado')
        """, (numero,)).fetchone()

        if pedido:
            print(f"Pedido #{pedido[0]} ainda está em andamento.")
            print("Finalize ou cancele o pedido primeiro.")
            return

        conn.execute("""
            UPDATE mesas SET status = 'Disponivel'
            WHERE numero = ?
        """, (numero,))

    print(f"Mesa {numero} liberada!")


# ==================================================
# 6. SISTEMA DE PEDIDOS
# ==================================================

def criar_pedido():

    print("\n========== NOVO PEDIDO ==========")

    cliente = ler_texto("Nome do cliente: ")

    print("\n1 - Mesa")
    print("2 - Balcão")
    print("3 - Delivery")

    opcao = ler_opcao("Escolha: ", ("1", "2", "3"))

    mesa = None
    endereco = None
    taxa = 0

    if opcao == "1":

        tipo = "balcao"

        mostrar_mesas()

        mesa = ler_inteiro("Número da mesa: ", 1, 10)

        with conectar() as conn:

            status = conn.execute("""
                SELECT status FROM mesas WHERE numero = ?
            """, (mesa,)).fetchone()[0]

            if status not in ("Disponivel", "Reservada", "Ocupada"):
                print("Mesa indisponível!")
                return

            ativo = conn.execute("""
                SELECT id FROM pedidos
                WHERE mesa_id = ?
                AND status NOT IN ('entregue', 'finalizado', 'cancelado')
            """, (mesa,)).fetchone()

            if ativo:
                print(f"Essa mesa já possui o pedido #{ativo[0]}.")
                return

            conn.execute("""
                UPDATE mesas SET status = 'Ocupada'
                WHERE numero = ?
            """, (mesa,))

    elif opcao == "2":
        tipo = "balcao"

    elif opcao == "3":

        tipo = "entrega"

        print("\nENDEREÇO DE ENTREGA")

        rua = ler_texto("Rua: ")
        numero = ler_texto("Número: ")
        bairro = ler_texto("Bairro: ")

        complemento = input(
            "Complemento (opcional): "
        ).strip()

        endereco = f"{rua}, {numero} - {bairro}"

        if complemento:
            endereco += f" - {complemento}"

        taxa = float(TAXA_ENTREGA)

    with conectar() as conn:

        cursor = conn.execute("""
            INSERT INTO pedidos
            (cliente, tipo, mesa_id, endereco, taxa_entrega)
            VALUES (?, ?, ?, ?, ?)
        """, (cliente, tipo, mesa, endereco, taxa))

        pedido_id = cursor.lastrowid

        if tipo == "entrega":
            conn.execute("""
                INSERT INTO entregas (pedido_id)
                VALUES (?)
            """, (pedido_id,))

    print("\nPedido criado com sucesso!")
    print(f"Número do pedido: {pedido_id}")

    if mesa:
        print(f"Mesa: {mesa}")

    if endereco:
        print(f"Endereço: {endereco}")
        print(f"Taxa de entrega: {dinheiro(TAXA_ENTREGA)}")

    while True:
        print("\n--- ADICIONAR PRODUTOS AO PEDIDO ---")
        produto = selecionar_produto()

        if produto is None:
            print("Tente selecionar o produto novamente.")
            continue

        id_produto, nome, tamanho, preco = produto
        quantidade = ler_inteiro("Quantidade: ", 1, 999)

        nome_completo = (
            nome if tamanho == "U"
            else f"{nome} ({tamanho})"
        )

        with conectar() as conn:
            conn.execute("""
                INSERT INTO itens_pedido
                (pedido_id, produto_id, nome_produto,
                 quantidade, preco_unitario)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(pedido_id, produto_id)
                DO UPDATE SET
                quantidade = quantidade + excluded.quantidade
            """, (
                pedido_id,
                id_produto,
                nome_completo,
                quantidade,
                preco
            ))

        print("\nProduto adicionado com sucesso!")

        if ler_sim_nao("Deseja adicionar outro produto? (S/N): ") == "n":
            break

    print("\nPedido finalizado com os produtos selecionados.")
    mostrar_pedido(pedido_id)


def calcular_total(pedido_id):

    with conectar() as conn:

        itens = conn.execute("""
            SELECT quantidade, preco_unitario
            FROM itens_pedido
            WHERE pedido_id = ?
        """, (pedido_id,)).fetchall()

        pedido = conn.execute("""
            SELECT taxa_entrega
            FROM pedidos WHERE id = ?
        """, (pedido_id,)).fetchone()

    total = Decimal("0.00")

    for quantidade, preco in itens:
        total += Decimal(str(preco)) * quantidade

    if pedido:
        total += Decimal(str(pedido[0] or 0))

    return total


def mostrar_pedido(pedido_id):

    with conectar() as conn:

        pedido = conn.execute("""
            SELECT id, cliente, tipo, mesa_id,
                   endereco, taxa_entrega, status,
                   pagamento, pago, saiu_entrega
            FROM pedidos
            WHERE id = ?
        """, (pedido_id,)).fetchone()

        if pedido is None:
            print("Pedido não encontrado!")
            return

        itens = conn.execute("""
            SELECT nome_produto, quantidade, preco_unitario
            FROM itens_pedido
            WHERE pedido_id = ?
            ORDER BY id
        """, (pedido_id,)).fetchall()

        cortesias = conn.execute("""
            SELECT produto FROM cortesias_pedido
            WHERE pedido_id = ?
            ORDER BY id
        """, (pedido_id,)).fetchall()

    print("\n========== PEDIDO ==========")
    print(f"Número: {pedido[0]}")
    print(f"Cliente: {pedido[1]}")

    if pedido[3]:
        print(f"Tipo: Mesa")
        print(f"Mesa: {pedido[3]}")
    elif pedido[2] == "entrega":
        print("Tipo: Delivery")
        print(f"Endereço: {pedido[4]}")
    else:
        print("Tipo: Balcão")

    status = pedido[6]

    if status == "pronto" and pedido[2] == "entrega":
        status = (
            "Saiu para entrega"
            if pedido[9] else "Pronto"
        )

    print(f"Status: {formatar_status(status)}")

    print("\n---------- PRODUTOS ----------")

    if not itens:
        print("Nenhum produto adicionado.")

    for nome, quantidade, preco in itens:

        subtotal = Decimal(str(preco)) * quantidade

        print(
            f"{nome} | {quantidade}x | "
            f"{dinheiro(subtotal)}"
        )

    if pedido[5] > 0:
        print(f"\nTaxa: {dinheiro(Decimal(str(pedido[5])))}")

    if cortesias:
        print("\n---------- CORTESIAS ----------")
        for (produto_cortesia,) in cortesias:
            print(f"{produto_cortesia} - GRÁTIS")

    print("--------------------------------")
    print(f"TOTAL: {dinheiro(calcular_total(pedido_id))}")
    print(f"Pagamento: {'Pago' if pedido[8] else 'Pendente'}")

    if pedido[7]:
        print(f"Forma de pagamento: {pedido[7]}")

    print("===============================")


def listar_pedidos():

    with conectar() as conn:
        pedidos = conn.execute("""
            SELECT id, cliente, tipo, mesa_id,
                   status, pago, saiu_entrega
            FROM pedidos
            ORDER BY id DESC
        """).fetchall()

    print("\n========== TODOS OS PEDIDOS ==========")

    if not pedidos:
        print("Nenhum pedido cadastrado.")
        return

    for p in pedidos:

        status = p[4]

        if p[2] == "entrega" and status == "pronto":
            status = (
                "Saiu para entrega"
                if p[6] else "Pronto"
            )

        tipo = (
            f"Mesa {p[3]}" if p[3]
            else "Delivery" if p[2] == "entrega"
            else "Balcão"
        )

        print(
            f"\nPedido #{p[0]} | {p[1]} | {tipo}"
        )
        print(f"Status: {formatar_status(status)}")
        print(f"Pagamento: {'Pago' if p[5] else 'Pendente'}")


def consultar_pedido():

    pedido_id = ler_inteiro("\nNúmero do pedido: ")
    mostrar_pedido(pedido_id)


# ==================================================
# 7. SISTEMA DE PAGAMENTO
# ==================================================

def finalizar_pagamento():

    if not exigir_caixa():
        return

    pedido_id = ler_inteiro("\nNúmero do pedido: ")

    with conectar() as conn:

        pedido = conn.execute("""
            SELECT pago, status
            FROM pedidos WHERE id = ?
        """, (pedido_id,)).fetchone()

        if pedido is None:
            print("Pedido não encontrado!")
            return

        if pedido[0]:
            print("Esse pedido já foi pago!")
            return

        if pedido[1] == "cancelado":
            print("Pedido cancelado não pode ser pago.")
            return

        quantidade = conn.execute("""
            SELECT COUNT(*) FROM itens_pedido
            WHERE pedido_id = ?
        """, (pedido_id,)).fetchone()[0]

        if quantidade == 0:
            print("Adicione produtos antes de pagar.")
            return

    mostrar_pedido(pedido_id)

    total = calcular_total(pedido_id)

    print("\n========== PAGAMENTO ==========")
    print("1 - Dinheiro")
    print("2 - Pix")
    print("3 - Cartão")

    formas = {
        "1": "Dinheiro",
        "2": "Pix",
        "3": "Cartão"
    }
    opcao = ler_opcao("Forma de pagamento: ", tuple(formas))

    cortesia_pendente = None

    if opcao == "1":
        while True:
            recebido = ler_dinheiro("Valor recebido: R$ ")
            if recebido >= total:
                break
            print("Dinheiro insuficiente! Informe um valor igual ou maior que o total.")

        troco = recebido - total
        caixa = caixa_aberto()
        resumo_caixa = calcular_resumo_caixa(caixa[0])
        dinheiro_disponivel = calcular_dinheiro_fisico(
            caixa[0], caixa[1], resumo_caixa[5], resumo_caixa[6]
        )

        if troco > 0 and dinheiro_disponivel < troco:
            cortesia_pendente = resolver_falta_troco(troco)
            troco = Decimal("0.00")
    else:
        recebido = total
        troco = Decimal("0.00")

    confirmacao = ler_sim_nao(
        "\nO pagamento foi recebido? (S/N): "
    )

    if confirmacao != "s":
        print("Pagamento não confirmado.")
        return

    if cortesia_pendente:
        registrar_cortesia(pedido_id, cortesia_pendente)

    caixa = caixa_aberto()

    with conectar() as conn:

        conn.execute("""
            UPDATE pedidos
            SET pagamento = ?,
                pago = 1,
                valor_pago = ?,
                valor_total = ?,
                valor_recebido = ?,
                troco = ?,
                caixa_id = ?
            WHERE id = ?
        """, (
            formas[opcao],
            float(total),
            float(total),
            float(recebido),
            float(troco),
            caixa[0],
            pedido_id
        ))

    print("\nPagamento registrado com sucesso!")
    print(f"Total: {dinheiro(total)}")

    if opcao == "1":
        print(f"Recebido: {dinheiro(recebido)}")
        print(f"Troco: {dinheiro(troco)}")


# ==================================================
# 8. STATUS E CANCELAMENTO
# ==================================================

def atualizar_status_pedido(pedido_id, delivery=False):

    with conectar() as conn:

        pedido = conn.execute("""
            SELECT tipo, status, mesa_id, saiu_entrega
            FROM pedidos WHERE id = ?
        """, (pedido_id,)).fetchone()

        if pedido is None:
            print("Pedido não encontrado!")
            return

        tipo, status, mesa, saiu = pedido

        if status in ("entregue", "finalizado", "cancelado"):
            print("Esse pedido já foi encerrado.")
            return

        if status == "aberto":
            novo_status = "em_preparo"
            novo_texto = "Em preparo"

        elif status == "em_preparo":
            novo_status = "pronto"
            novo_texto = "Pronto"

        elif status == "pronto" and tipo == "entrega" and not saiu:

            confirmar = ler_sim_nao("O entregador saiu? (S/N): ")

            if confirmar != "s":
                return

            conn.execute("""
                UPDATE pedidos SET saiu_entrega = 1
                WHERE id = ?
            """, (pedido_id,))

            print("Entregador saiu para entrega!")
            return

        elif status == "pronto":
            novo_status = "entregue"
            novo_texto = "Entregue"

        else:
            print("Status não reconhecido.")
            return

        conn.execute("""
            UPDATE pedidos SET status = ?
            WHERE id = ?
        """, (novo_status, pedido_id))

        if novo_status == "entregue" and mesa:
            conn.execute("""
                UPDATE mesas SET status = 'Disponivel'
                WHERE numero = ?
            """, (mesa,))

    print(f"\nPedido atualizado: {novo_texto}")


def atualizar_status():

    pedido_id = ler_inteiro("\nNúmero do pedido: ")

    atualizar_status_pedido(pedido_id)


def cancelar_pedido():

    pedido_id = ler_inteiro("\nNúmero do pedido: ")

    with conectar() as conn:

        pedido = conn.execute("""
            SELECT status, mesa_id, pago
            FROM pedidos WHERE id = ?
        """, (pedido_id,)).fetchone()

        estorno = conn.execute("""
            SELECT id FROM estornos_pedido WHERE pedido_id = ?
        """, (pedido_id,)).fetchone()

        if pedido is None:
            print("Pedido não encontrado!")
            return

        status, mesa, pago = pedido

        if status in ("entregue", "finalizado", "cancelado"):
            print("Não é possível cancelar esse pedido.")
            return

        if pago and not estorno:
            print("Pedido pago. Faça o estorno antes de cancelar.")
            return

        confirmar = ler_sim_nao(
            "Deseja realmente cancelar? (S/N): "
        )

        if confirmar != "s":
            return

        conn.execute("""
            UPDATE pedidos SET status = 'cancelado'
            WHERE id = ?
        """, (pedido_id,))

        if mesa:
            conn.execute("""
                UPDATE mesas SET status = 'Disponivel'
                WHERE numero = ?
            """, (mesa,))

    print("Pedido cancelado com sucesso!")


def finalizar_pedido():
    pedido_id = ler_inteiro("\\nNúmero do pedido: ")

    with conectar() as conn:
        pedido = conn.execute("""
            SELECT status, pago, mesa_id
            FROM pedidos WHERE id = ?
        """, (pedido_id,)).fetchone()

        if pedido is None:
            print("Pedido não encontrado!")
            return

        status, pago, mesa = pedido

        if status in ("cancelado", "finalizado"):
            print("Esse pedido já foi encerrado.")
            return

        if not pago:
            print("Não é possível finalizar um pedido sem pagamento.")
            return

        confirmar = ler_sim_nao("Confirma a finalização do pedido? (S/N): ")
        if confirmar != "s":
            print("Finalização cancelada.")
            return

        conn.execute("""
            UPDATE pedidos SET status = 'finalizado'
            WHERE id = ?
        """, (pedido_id,))

        if mesa:
            conn.execute("""
                UPDATE mesas SET status = 'Disponivel'
                WHERE numero = ?
            """, (mesa,))

    print("Pedido finalizado com sucesso!")


def realizar_estorno():
    pedido_id = ler_inteiro("\\nNúmero do pedido: ")

    with conectar() as conn:
        pedido = conn.execute("""
            SELECT cliente, status, pago, pagamento, valor_pago, caixa_id, mesa_id
            FROM pedidos WHERE id = ?
        """, (pedido_id,)).fetchone()

        if pedido is None:
            print("Pedido não encontrado!")
            return

        cliente, status, pago, pagamento, valor_pago, caixa_original, mesa = pedido

        if not pago:
            print("Esse pedido não possui pagamento registrado.")
            return

        if status == "cancelado":
            print("Esse pedido já está cancelado.")
            return

        existente = conn.execute("""
            SELECT id FROM estornos_pedido WHERE pedido_id = ?
        """, (pedido_id,)).fetchone()

        if existente:
            print("Esse pedido já possui um estorno registrado.")
            return

        valor = Decimal(str(valor_pago or 0))
        if valor <= 0:
            print("O valor pago do pedido é inválido para estorno.")
            return

        print("\\n========== CONFIRMAÇÃO DE ESTORNO ==========")
        print(f"Pedido: #{pedido_id}")
        print(f"Cliente: {cliente}")
        print(f"Forma de pagamento: {pagamento}")
        print(f"Valor a estornar: {dinheiro(valor)}")
        print("Ao confirmar, o pedido será marcado como cancelado.")
        print("Faça também a devolução pelo banco/operadora, se aplicável.")

        confirmar = ler_sim_nao("Confirma que a devolução foi realizada e deseja registrar? (S/N): ")
        if confirmar != "s":
            print("Estorno cancelado.")
            return

        agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        conn.execute("""
            INSERT INTO estornos_pedido
            (pedido_id, caixa_id, valor, pagamento, descricao, data)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            pedido_id, caixa_original, float(valor), pagamento,
            f"Estorno do pedido #{pedido_id}", agora
        ))

        conn.execute("""
            UPDATE pedidos SET status = 'cancelado'
            WHERE id = ?
        """, (pedido_id,))

        if mesa:
            conn.execute("""
                UPDATE mesas SET status = 'Disponivel'
                WHERE numero = ?
            """, (mesa,))

    print("\\nEstorno registrado com sucesso!")
    print(f"Valor: {dinheiro(valor)}")
    print("Pedido cancelado e estorno lançado no caixa.")


# ==================================================
# 9. SISTEMA DE DELIVERY
# ==================================================

def listar_entregas():

    with conectar() as conn:

        entregas = conn.execute("""
            SELECT p.id, p.cliente, p.endereco,
                   p.status, p.pago, p.saiu_entrega
            FROM pedidos p
            INNER JOIN entregas e ON p.id = e.pedido_id
            WHERE p.status NOT IN ('entregue', 'finalizado', 'cancelado')
            ORDER BY p.id
        """).fetchall()

    print("\n========== DELIVERY PENDENTE ==========")

    if not entregas:
        print("Não existem entregas pendentes.")
        return

    for e in entregas:

        status = e[3]

        if status == "pronto":
            status = (
                "Saiu para entrega"
                if e[5] else "Pronto"
            )

        print("\n--------------------------------")
        print(f"Pedido: #{e[0]}")
        print(f"Cliente: {e[1]}")
        print(f"Endereço: {e[2]}")
        print(f"Situação: {formatar_status(status)}")
        print(f"Pagamento: {'Pago' if e[4] else 'Pendente'}")

    print("--------------------------------------")


def atualizar_entrega():

    listar_entregas()

    pedido_id = ler_inteiro(
        "\nNúmero do pedido: "
    )

    with conectar() as conn:

        pedido = conn.execute("""
            SELECT id FROM pedidos
            WHERE id = ?
            AND tipo = 'entrega'
            AND status NOT IN ('entregue', 'finalizado', 'cancelado')
        """, (pedido_id,)).fetchone()

    if pedido is None:
        print("Entrega não encontrada!")
        return

    atualizar_status_pedido(pedido_id, delivery=True)


# ==================================================
# 10. RELATÓRIO DE VENDAS
# ==================================================

def relatorio_vendas():

    with conectar() as conn:

        vendas = conn.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(valor_total), 0),
                COALESCE(SUM(CASE
                    WHEN pagamento = 'Dinheiro'
                    THEN valor_total ELSE 0 END), 0),
                COALESCE(SUM(CASE
                    WHEN pagamento = 'Pix'
                    THEN valor_total ELSE 0 END), 0),
                COALESCE(SUM(CASE
                    WHEN pagamento = 'Cartão'
                    THEN valor_total ELSE 0 END), 0)
            FROM pedidos
            WHERE pago = 1
        """).fetchone()

        estornos = conn.execute("""
            SELECT
                COALESCE(SUM(CASE WHEN pagamento = 'Dinheiro' THEN valor ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN pagamento = 'Pix' THEN valor ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN pagamento = 'Cartão' THEN valor ELSE 0 END), 0),
                COALESCE(SUM(valor), 0)
            FROM estornos_pedido
        """).fetchone()

        pendentes = conn.execute("""
            SELECT COUNT(*) FROM pedidos
            WHERE pago = 0 AND status != 'cancelado'
        """).fetchone()[0]

    qtd, total, dinheiro_vendas, pix, cartao = vendas
    estorno_dinheiro, estorno_pix, estorno_cartao, estorno_total = estornos

    total = max(0, total - estorno_total)
    dinheiro_vendas = max(0, dinheiro_vendas - estorno_dinheiro)
    pix = max(0, pix - estorno_pix)
    cartao = max(0, cartao - estorno_cartao)

    print("\n========== RELATÓRIO GERAL DE VENDAS ==========")
    print(f"Pedidos pagos: {qtd}")
    print(f"Pedidos aguardando pagamento: {pendentes}")
    print(f"Faturamento líquido: {dinheiro(Decimal(str(total)))}")
    print(f"Total estornado: {dinheiro(Decimal(str(estorno_total)))}")

    print("\n---------- FORMAS DE PAGAMENTO ----------")
    print(f"Dinheiro: {dinheiro(Decimal(str(dinheiro_vendas)))}")
    print(f"Pix: {dinheiro(Decimal(str(pix)))}")
    print(f"Cartão: {dinheiro(Decimal(str(cartao)))}")
    print("===============================================")


# ==================================================
# 11. MENU PRINCIPAL
# ==================================================

def menu_principal():

    criar_tabelas()

    while True:

        print("\n")
        print("========================================")
        print("          SISTEMA DE PIZZARIA")
        print("========================================")
        print("1  - Sistema de caixa")
        print("2  - Criar novo pedido")
        print("3  - Consultar pedido")
        print("4  - Listar todos os pedidos")
        print("5  - Realizar pagamento")
        print("6  - Atualizar status do pedido")
        print("7  - Cancelar pedido")
        print("----------------------------------------")
        print("8  - Mostrar cardápio")
        print("9  - Mostrar mesas")
        print("10 - Ocupar mesa")
        print("11 - Liberar mesa")
        print("12 - Reservar mesa")
        print("----------------------------------------")
        print("13 - Listar entregas")
        print("14 - Atualizar entrega")
        print("----------------------------------------")
        print("15 - Relatório geral de vendas")
        print("16 - Finalizar pedido")
        print("17 - Estornar pedido pago")
        print("0  - Sair")
        print("========================================")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            menu_caixa()
        elif opcao == "2":
            criar_pedido()
        elif opcao == "3":
            consultar_pedido()
        elif opcao == "4":
            listar_pedidos()
        elif opcao == "5":
            finalizar_pagamento()
        elif opcao == "6":
            atualizar_status()
        elif opcao == "7":
            cancelar_pedido()
        elif opcao == "8":
            mostrar_cardapio()
        elif opcao == "9":
            mostrar_mesas()
        elif opcao == "10":
            ocupar_mesa()
        elif opcao == "11":
            liberar_mesa()
        elif opcao == "12":
            reservar_mesa()
        elif opcao == "13":
            listar_entregas()
        elif opcao == "14":
            atualizar_entrega()
        elif opcao == "15":
            relatorio_vendas()
        elif opcao == "16":
            finalizar_pedido()
        elif opcao == "17":
            realizar_estorno()
        elif opcao == "0":
            print("\nVolte sempre à nossa pizzaria. Até mais!")
            break
        else:
            print("\nOpção inválida!")


# ==================================================
# 12. INICIAR SISTEMA
# ==================================================

if __name__ == "__main__":

    try:
        menu_principal()

    except KeyboardInterrupt:
        print("\n\nSistema encerrado pelo usuário.")

    except sqlite3.Error as erro:
        print(f"\nErro no banco de dados: {erro}")
1