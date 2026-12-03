# 🍕 Pizzaria dos Irmãos

Sistema de gerenciamento de pedidos, mesas, caixa e delivery, desenvolvido em Python com persistência de dados em SQLite. O programa funciona em modo texto (terminal), apresentando menus para que o usuário registre pedidos, acompanhe seu andamento e controle operações financeiras da pizzaria.

> **Projeto acadêmico** — Disciplina: Coding · Turma: 2º período — manhã.

## Sumário

- [1. Apresentação do projeto](#1-apresentação-do-projeto)
- [2. Integrantes da equipe](#2-integrantes-da-equipe)
- [3. Tecnologias utilizadas](#3-tecnologias-utilizadas)
- [4. Funcionalidades do sistema](#4-funcionalidades-do-sistema)
- [5. Estrutura e funcionamento do código](#5-estrutura-e-funcionamento-do-código)
- [6. Fluxogramas](#6-fluxogramas)
- [7. Demonstração do sistema](#7-demonstração-do-sistema)
- [8. Pré-requisitos](#8-pré-requisitos)
- [9. Tutorial de instalação e execução](#9-tutorial-de-instalação-e-execução)
- [10. Outras alternativas de execução](#10-outras-alternativas-de-execução)
- [11. Possíveis erros e soluções](#11-possíveis-erros-e-soluções)
- [12. Considerações finais](#12-considerações-finais)

---

## 1. Apresentação do projeto

O **Pizzaria dos Irmãos** é um sistema de gerenciamento desenvolvido para centralizar operações comuns de uma pizzaria em uma aplicação de terminal. Seu objetivo é organizar o cadastro operacional de pedidos, o acompanhamento de mesas e entregas, o registro de pagamentos e o controle de caixa.

O projeto aborda dificuldades associadas ao controle manual e à dispersão de informações, como retrabalho, dificuldade para localizar pedidos e risco de inconsistências entre pedidos, pagamentos e disponibilidade das mesas. Para isso, utiliza funções, validações de entrada e armazenamento persistente em um banco de dados SQLite.

O sistema é uma aplicação de linha de comando: a interação ocorre por meio de opções numéricas, mensagens e solicitações de dados digitados pelo usuário. Não há interface gráfica implementada no código entregue.

## 2. Integrantes da equipe

**Equipe: Pizzaria dos Irmãos**  
**Turma:** 2º período — manhã  
**Disciplina:** Coding

| Integrante | Responsabilidade indicada na apresentação |
|---|---|
| Cassio | README e GitHub |
| Caio Victor | Funções de menu e slides |
| João Pedro | Sistema de entrega e delivery |
| Nilson | Funções de caixa e pedido |
| Jim Allan | Testes e correções |

A apresentação também destaca que todos os integrantes devem conhecer o funcionamento geral do projeto.

## 3. Tecnologias utilizadas

| Tecnologia / recurso | Utilização no projeto |
|---|---|
| **Python** | Linguagem utilizada na implementação das regras, menus, validações e operações do sistema. |
| **SQLite** | Banco de dados relacional utilizado para armazenar produtos, mesas, pedidos, itens, entregas, caixas, movimentações e cortesias. |
| **`sqlite3`** | Módulo da biblioteca padrão do Python usado para conectar ao SQLite e executar comandos SQL. |
| **`decimal`** | Utilizado para representar e calcular valores monetários com `Decimal`, reduzindo problemas de precisão comuns em cálculos com ponto flutuante. |
| **`datetime`** | Utilizado para registrar datas e horários de abertura, fechamento, movimentações e cortesias. |
| **SQL** | Linguagem utilizada para criar tabelas, consultar registros, inserir dados e atualizar informações. |
| **Visual Studio Code (VS Code)** | Ambiente recomendado neste documento para editar e executar o arquivo Python; não é uma dependência do programa. |

**Dependências externas Python:** o código analisado importa somente módulos da biblioteca padrão (`sqlite3`, `decimal` e `datetime`). Portanto, não há instalação de pacotes com `pip` nem arquivo `requirements.txt` necessário para executar a versão atual.

## 4. Funcionalidades do sistema

### 4.1. Menu principal

Ao iniciar, o sistema prepara o banco de dados e apresenta um menu com as opções de 0 a 15. Após a execução de uma funcionalidade, o fluxo retorna ao menu principal. A opção `0` encerra o programa.

| Opção | Funcionalidade |
|---:|---|
| 1 | Acessar o sistema de caixa |
| 2 | Criar novo pedido |
| 3 | Consultar um pedido pelo número |
| 4 | Listar todos os pedidos |
| 5 | Realizar pagamento |
| 6 | Atualizar status do pedido |
| 7 | Cancelar pedido |
| 8 | Mostrar cardápio |
| 9 | Mostrar mesas |
| 10 | Ocupar mesa |
| 11 | Liberar mesa |
| 12 | Reservar mesa |
| 13 | Listar entregas pendentes |
| 14 | Atualizar entrega |
| 15 | Exibir relatório geral de vendas |
| 0 | Sair do sistema |

### 4.2. Pedidos

- Solicita o nome do cliente e o tipo de atendimento: mesa, balcão ou delivery.
- Para mesa, apresenta as mesas de 1 a 10, verifica se há pedido ativo associado e atualiza a mesa para `Ocupada`.
- Para delivery, solicita rua, número e bairro; o complemento é opcional. A taxa de entrega está definida no código como **R$ 9,00**.
- Cria o pedido no banco e, para delivery, cria também o registro correspondente na tabela `entregas`.
- Permite selecionar produtos pelo nome completo. Para pizzas, o tamanho deve ser informado, por exemplo, `Pizza de Frango (M)`.
- Valida a quantidade entre 1 e 999 e permite adicionar mais produtos ao mesmo pedido.
- Se o mesmo produto for adicionado novamente ao pedido, a quantidade existente é somada.
- Exibe os dados do pedido, produtos, subtotais, taxa quando aplicável, total e situação do pagamento.

**Particularidade do código:** pedidos de mesa são gravados com `tipo = 'balcao'` e identificados pela presença de `mesa_id`. O tipo `entrega` é utilizado para pedidos de delivery.

### 4.3. Consultas e cardápio

- Exibe produtos organizados nas categorias pizzas, sobremesas e bebidas.
- Consulta um pedido por seu identificador e apresenta seus dados e itens.
- Lista pedidos em ordem decrescente de identificador.
- Calcula o total somando quantidade × preço unitário e, quando existente, a taxa de entrega.
- Exibe cortesias separadamente dos itens pagos.

O cardápio inicial inserido quando a tabela `produtos` está vazia contém pizzas em três tamanhos (P, M e G), sobremesas e bebidas. O programa não apresenta, nesta versão, opções de cadastro, edição ou exclusão de produtos pelo menu.

### 4.4. Pagamentos

- Exige que exista um caixa aberto antes de iniciar o pagamento.
- Verifica se o pedido existe, se ainda não foi pago, se não está cancelado e se possui pelo menos um item.
- Oferece as formas de pagamento **Dinheiro**, **Pix** e **Cartão**.
- Para dinheiro, solicita um valor recebido igual ou superior ao total e calcula o troco.
- Compara o troco necessário com o dinheiro físico disponível no caixa.
- Se não houver dinheiro físico suficiente para o troco, registra uma cortesia: refrigerante quando o troco for inferior a R$ 10,00; caso contrário, pizza de calabresa. Nessa situação, o troco é definido como zero.
- Solicita confirmação de recebimento antes de registrar o pagamento.
- Atualiza o pedido com forma de pagamento, valores e identificação do caixa.

### 4.5. Status e cancelamento

Os status internos utilizados são `aberto`, `em_preparo`, `pronto`, `entregue` e `cancelado`.

- A atualização percorre o fluxo `aberto` → `em_preparo` → `pronto` → `entregue`.
- Para delivery no status `pronto`, o sistema pergunta se o entregador saiu. Se confirmado, marca `saiu_entrega = 1` e mantém o status `pronto`; a listagem passa a apresentar “Saiu para entrega”.
- Quando um pedido associado a uma mesa chega ao status `entregue`, a mesa é liberada.
- O cancelamento não é permitido para pedidos já entregues, já cancelados ou pagos. Para pedidos pagos, a mensagem do sistema orienta realizar o estorno antes do cancelamento.
- O cancelamento exige confirmação e, se o pedido estiver associado a uma mesa, libera a mesa.

### 4.6. Mesas

- Exibe o número e o status das dez mesas criadas na inicialização.
- Permite ocupar ou reservar uma mesa somente quando seu status é `Disponivel`.
- Permite liberar uma mesa que ainda não esteja disponível, desde que não exista pedido associado em andamento (status diferente de entregue ou cancelado).
- Ao criar um pedido para mesa, o sistema verifica se existe outro pedido ativo associado àquela mesa.

### 4.7. Caixa

O submenu do caixa oferece:

1. Abrir caixa, informando o dinheiro inicial; não permite abrir outro enquanto houver um caixa aberto.
2. Consultar resumo de vendas por forma de pagamento, faturamento, quantidade de pedidos, entradas, retiradas e dinheiro físico.
3. Registrar entrada ou retirada, com valor maior que zero e motivo obrigatório. Retiradas não podem superar o dinheiro físico disponível.
4. Fechar caixa, informar o dinheiro contado, calcular diferença entre o valor contado e o esperado e confirmar o fechamento.
5. Consultar o histórico dos caixas.

O cálculo de dinheiro físico considera o valor inicial, o valor de pagamentos em dinheiro descontado do troco, as entradas e as retiradas.

### 4.8. Delivery e relatório de vendas

- Lista entregas associadas à tabela `entregas`, exceto pedidos entregues ou cancelados.
- Exibe pedido, cliente, endereço, situação e pagamento.
- Antes de atualizar uma entrega, verifica se o pedido existe, é do tipo `entrega` e ainda não foi encerrado.
- O relatório geral apresenta quantidade de pedidos pagos, pedidos aguardando pagamento, faturamento total e totais recebidos em dinheiro, Pix e cartão.

## 5. Estrutura e funcionamento do código

### 5.1. Organização dos arquivos

A versão fornecida contém um arquivo principal Python, `pizzariaV2.py`. O banco `pizzaria.db` é criado automaticamente na primeira execução, no diretório de trabalho em que o programa é iniciado.

```text
pizzaria-dos-irmaos/
├── pizzariaV2.py
├── pizzaria.db                 # criado automaticamente ao executar
├── README.md
└── assets/
    ├── fluxogramas/
    └── prints/
```

### 5.2. Banco de dados

A função `conectar()` abre a conexão com o arquivo SQLite e ativa `PRAGMA foreign_keys = ON`. A função `criar_tabelas()` cria as tabelas caso ainda não existam, adiciona algumas colunas ausentes em bancos de versões anteriores, recupera nomes de itens antigos e prepara as mesas e o cardápio inicial.

| Tabela | Finalidade |
|---|---|
| `produtos` | Produtos, categorias, tamanhos e preços. |
| `mesas` | Número e situação de cada mesa. |
| `pedidos` | Cliente, modalidade, mesa/endereço, status, taxa e informações de pagamento. |
| `itens_pedido` | Produtos e quantidades vinculados a cada pedido. |
| `entregas` | Identifica pedidos que pertencem ao fluxo de delivery. |
| `caixas` | Abertura, fechamento, valores e totais do caixa. |
| `movimentacoes_caixa` | Entradas e retiradas vinculadas a um caixa. |
| `cortesias_pedido` | Cortesias registradas separadamente dos itens cobrados. |

### 5.3. Funções principais

| Grupo | Funções | Responsabilidade |
|---|---|---|
| Banco de dados | `conectar()`, `adicionar_coluna()`, `criar_tabelas()` | Conectar ao SQLite, criar estruturas e preparar dados iniciais. |
| Validação e formatação | `normalizar()`, `dinheiro()`, `ler_inteiro()`, `ler_texto()`, `ler_opcao()`, `ler_sim_nao()`, `formatar_status()`, `ler_dinheiro()` | Padronizar textos, formatar valores e validar entradas. |
| Apoio ao caixa | `caixa_aberto()`, `exigir_caixa()`, `calcular_resumo_caixa()`, `calcular_dinheiro_fisico()`, `registrar_cortesia()`, `resolver_falta_troco()` | Verificar caixa, consolidar valores e tratar falta de troco. |
| Caixa | `abrir_caixa()`, `mostrar_resumo_caixa()`, `movimentar_caixa()`, `fechar_caixa()`, `historico_caixas()`, `menu_caixa()` | Controlar o ciclo do caixa e suas movimentações. |
| Cardápio | `mostrar_cardapio()`, `selecionar_produto()` | Consultar produtos e localizar um produto pelo nome completo. |
| Mesas | `mostrar_mesas()`, `ocupar_mesa()`, `reservar_mesa()`, `liberar_mesa()` | Consultar e alterar a situação das mesas. |
| Pedidos | `criar_pedido()`, `calcular_total()`, `mostrar_pedido()`, `listar_pedidos()`, `consultar_pedido()` | Criar, calcular, apresentar e consultar pedidos. |
| Pagamento | `finalizar_pagamento()` | Validar e registrar pagamentos. |
| Status e cancelamento | `atualizar_status_pedido()`, `atualizar_status()`, `cancelar_pedido()` | Avançar status e cancelar pedidos elegíveis. |
| Delivery | `listar_entregas()`, `atualizar_entrega()` | Consultar entregas pendentes e encaminhar atualização. |
| Relatórios e navegação | `relatorio_vendas()`, `menu_principal()` | Consolidar vendas e controlar o menu principal. |

### 5.4. Fluxo de execução

1. O interpretador executa o bloco protegido por `if __name__ == "__main__"`.
2. `menu_principal()` chama `criar_tabelas()` antes de exibir as opções.
3. O sistema apresenta o menu e lê a opção digitada.
4. A estrutura `if / elif / else` encaminha para a função correspondente ou informa opção inválida.
5. As funções solicitam dados, aplicam validações e executam consultas ou alterações no SQLite.
6. Ao terminar uma operação, o controle retorna ao menu principal. A opção `0` encerra o laço.
7. `KeyboardInterrupt` é tratado com uma mensagem de encerramento; erros `sqlite3.Error` são exibidos no bloco principal.

### 5.5. Conceitos de programação aplicados

- Funções para dividir o sistema em responsabilidades.
- Condicionais `if`, `elif` e `else` para decisões e regras de negócio.
- Laços `while` para manter menus e repetir entradas inválidas.
- Laços `for` e `range()` para percorrer registros e criar as dez mesas.
- Dicionários e tuplas para organizar opções e dados.
- Tratamento de exceções com `try / except` nas entradas numéricas e na execução principal.
- Operações SQL `CREATE`, `SELECT`, `INSERT` e `UPDATE`.

## 6. Fluxogramas

Os oito diagramas a seguir acompanham o código e detalham a visão geral e os principais módulos. Clique nas imagens para abrir os arquivos em tamanho original.

### 6.1. Visão geral do sistema

Apresenta a inicialização, a preparação do SQLite, o menu principal e o direcionamento para as funcionalidades.

[![Visão geral](assets/fluxogramas/01-visao-geral.png)](assets/fluxogramas/01-visao-geral.png)

### 6.2. Criação de pedidos

Representa a identificação do cliente, a escolha da modalidade, as verificações de mesa ou endereço de delivery, a inclusão de produtos e a finalização do pedido.

[![Criação de pedidos](assets/fluxogramas/02-criacao-de-pedidos.png)](assets/fluxogramas/02-criacao-de-pedidos.png)

### 6.3. Realização de pagamentos

Mostra as verificações do caixa e do pedido, a seleção da forma de pagamento, o cálculo do troco e o registro do pagamento.

[![Pagamentos](assets/fluxogramas/03-realizacao-de-pagamentos.png)](assets/fluxogramas/03-realizacao-de-pagamentos.png)

### 6.4. Atualização de status e cancelamento

Apresenta as transições de status, a confirmação de saída do entregador e as condições que permitem ou impedem o cancelamento.

[![Status e cancelamento](assets/fluxogramas/04-atualizacao-de-status-e-cancelamento.png)](assets/fluxogramas/04-atualizacao-de-status-e-cancelamento.png)

### 6.5. Sistema de caixa

Detalha abertura, resumo, entradas e retiradas, conferência, fechamento e histórico.

[![Sistema de caixa](assets/fluxogramas/05-sistema-de-caixa.png)](assets/fluxogramas/05-sistema-de-caixa.png)

### 6.6. Gerenciamento de mesas

Mostra consulta, ocupação, reserva e liberação, incluindo a verificação de pedidos em andamento.

[![Gerenciamento de mesas](assets/fluxogramas/06-gerenciamento-de-mesas.png)](assets/fluxogramas/06-gerenciamento-de-mesas.png)

### 6.7. Gerenciamento de delivery

Apresenta a listagem de entregas pendentes e a validação antes da atualização do andamento.

[![Delivery](assets/fluxogramas/07-gerenciamento-de-delivery.png)](assets/fluxogramas/07-gerenciamento-de-delivery.png)

### 6.8. Consultas e relatórios

Reúne consulta individual, listagem de pedidos, exibição do cardápio e relatório de vendas.

[![Consultas e relatórios](assets/fluxogramas/08-consultas-e-relatorios.png)](assets/fluxogramas/08-consultas-e-relatorios.png)

**Arquivos complementares:** o diretório `assets/fluxogramas/` também contém a versão editável em Mermaid e o PDF com os diagramas.

## 7. Demonstração do sistema

As imagens abaixo são capturas reais fornecidas junto ao projeto. Todas as dez capturas individuais foram mantidas na pasta `assets/prints/`. Algumas registram mensagens equivalentes em capturas separadas; elas foram preservadas para não descartar material enviado.

### 7.1. Menu principal

Apresenta as opções disponíveis para navegar pelos módulos do sistema.

![Menu principal](assets/prints/01-menu-principal.png)

### 7.2. Criação do pedido

Demonstra a solicitação do cliente e a confirmação da criação do pedido e inclusão do produto.

![Criação do pedido](assets/prints/02-criacao-do-pedido.png)

### 7.3. Consulta do pedido

Exibe o identificador, cliente, modalidade, produto, quantidade, total e situação do pagamento.

![Consulta do pedido](assets/prints/03-consulta-do-pedido.png)

### 7.4. Atualização de status

Mostra a alteração do status do pedido para “Em preparo”.

![Atualização de status](assets/prints/04-atualizacao-de-status.png)

### 7.5. Cancelamento confirmado

Registra a confirmação do usuário e a mensagem de cancelamento concluído.

![Cancelamento confirmado](assets/prints/05-cancelamento-confirmado.png)

### 7.6. Validação de produto não encontrado

Demonstra a mensagem apresentada quando o nome do produto não corresponde à forma esperada, incluindo a orientação para informar o tamanho da pizza.

![Produto não encontrado](assets/prints/06-validacao-produto-nao-encontrado.png)

### 7.7. Confirmação de pedido — captura adicional

Captura adicional da mensagem de pedido criado e produto adicionado com sucesso.

![Confirmação de pedido](assets/prints/07-confirmacao-de-pedido.png)

### 7.8. Mensagem de produto não encontrado — captura adicional

Captura adicional da validação de produto não localizado.

![Mensagem de produto não encontrado](assets/prints/08-mensagem-de-produto-nao-encontrado.png)

### 7.9. Opção inválida

Demonstra o tratamento de uma opção fora do intervalo do menu.

![Opção inválida](assets/prints/09-opcao-invalida.png)

### 7.10. Cancelamento confirmado — captura adicional

Captura adicional da confirmação e conclusão do cancelamento.

![Cancelamento adicional](assets/prints/10-cancelamento-confirmado-detalhe.png)

## 8. Pré-requisitos

- **Python:** a sintaxe utilizada requer Python 3.6 ou superior. Para uma instalação atual e com suporte, recomenda-se utilizar uma versão estável recente do Python 3.
- **SQLite:** o código utiliza a operação `ON CONFLICT ... DO UPDATE`, disponível a partir do SQLite 3.24.0. A versão da biblioteca SQLite vinculada ao Python deve ser igual ou superior a essa.
- **Terminal:** Prompt de Comando, PowerShell, terminal integrado do VS Code ou terminal de outro sistema operacional.
- **Editor (opcional):** Visual Studio Code ou outro editor compatível com Python.
- **Conexão com a internet:** necessária apenas para baixar Python, VS Code ou extensões; não é necessária para executar o sistema depois de instalado.

O módulo `sqlite3` já faz parte da biblioteca padrão do Python. Não é necessário instalar o SQLite separadamente para o uso normal do programa.

Para verificar as versões instaladas:

```bash
python --version
python -c "import sqlite3; print(sqlite3.sqlite_version)"
```

No Windows, também é possível usar `py` no lugar de `python`.

## 9. Tutorial de instalação e execução

### 9.1. Instalar o Python

1. Acesse [python.org/downloads](https://www.python.org/downloads/).
2. Baixe uma versão estável atual do Python 3 compatível com seu sistema operacional.
3. Execute o instalador.
4. **No Windows:** marque a opção **Add Python to PATH**, se ela estiver disponível na primeira tela do instalador.
5. Conclua a instalação.
6. Abra o Prompt de Comando ou PowerShell e execute:

```powershell
py --version
py -c "import sqlite3; print(sqlite3.sqlite_version)"
```

Se `py` não for reconhecido, tente:

```powershell
python --version
python -c "import sqlite3; print(sqlite3.sqlite_version)"
```

Confirme que o Python está instalado e que a versão do SQLite exibida é 3.24.0 ou superior.

### 9.2. Instalar o Visual Studio Code

1. Acesse [code.visualstudio.com](https://code.visualstudio.com/).
2. Baixe o instalador correspondente ao seu sistema operacional.
3. Execute o instalador e conclua as etapas indicadas.
4. Abra o Visual Studio Code.

### 9.3. Preparar a pasta do projeto

1. Crie uma pasta no computador com o nome `pizzaria-dos-irmaos`.
2. Coloque dentro dela o arquivo `pizzariaV2.py`.
3. Se estiver usando o pacote de documentação, mantenha também o `README.md` e a pasta `assets`.
4. No VS Code, clique em **Arquivo > Abrir Pasta...** e selecione `pizzaria-dos-irmaos`.

A estrutura mínima para executar o programa é:

```text
pizzaria-dos-irmaos/
└── pizzariaV2.py
```

### 9.4. Instalar a extensão Python no VS Code

1. No VS Code, clique no ícone **Extensões** na barra lateral (ou pressione `Ctrl + Shift + X`).
2. Pesquise por **Python**.
3. Instale a extensão **Python**, publicada pela Microsoft.
4. Se o VS Code solicitar, selecione o interpretador Python instalado: pressione `Ctrl + Shift + P`, procure **Python: Select Interpreter** e escolha a instalação desejada.

A extensão auxilia na edição e execução, mas o programa também pode ser iniciado diretamente pelo terminal.

### 9.5. Abrir o terminal integrado

No VS Code, selecione **Terminal > Novo Terminal**. O terminal deverá abrir na pasta do projeto. Confira o conteúdo da pasta com:

```powershell
 dir
```

Verifique se `pizzariaV2.py` aparece na listagem.

### 9.6. Executar o sistema

No terminal integrado do VS Code, execute no Windows:

```powershell
py pizzariaV2.py
```

Se o comando `py` não estiver disponível:

```powershell
python pizzariaV2.py
```

No macOS ou Linux, normalmente utilize:

```bash
python3 pizzariaV2.py
```

### 9.7. Utilizar o programa

1. O sistema prepara o banco de dados e apresenta o menu principal.
2. Digite o número da funcionalidade desejada e pressione `Enter`.
3. Informe os dados solicitados pelo programa. Campos obrigatórios são validados e, quando aplicável, o sistema repete a solicitação até receber uma entrada válida.
4. Para criar uma pizza, informe o nome e o tamanho no formato exibido no cardápio, por exemplo `Pizza de Calabresa (M)`.
5. Para realizar pagamentos, abra o caixa primeiro.
6. Para sair, digite `0` no menu principal.

Na primeira execução, o arquivo `pizzaria.db` é criado automaticamente no diretório de trabalho atual. Nas execuções seguintes, o programa reutiliza esse arquivo, preservando os registros. Faça cópias de segurança desse arquivo se precisar preservar os dados.

## 10. Outras alternativas de execução

O programa utiliza Python e módulos da biblioteca padrão, portanto pode ser executado em outros ambientes que tenham uma instalação compatível de Python e SQLite.

| Ferramenta | Como executar |
|---|---|
| **IDLE** | Abra o arquivo `pizzariaV2.py` no IDLE e use **Run > Run Module** (ou `F5`). |
| **Thonny** | Abra o arquivo no Thonny, selecione o interpretador Python instalado e clique em **Run**. |
| **PyCharm** | Abra a pasta do projeto, configure um interpretador Python e execute `pizzariaV2.py`. |
| **Terminal do sistema** | Acesse a pasta do projeto com `cd` e execute `py pizzariaV2.py` (Windows), `python pizzariaV2.py` ou `python3 pizzariaV2.py` (macOS/Linux). |

Links oficiais: [IDLE / Python](https://docs.python.org/3/library/idle.html) · [Thonny](https://thonny.org/) · [PyCharm](https://www.jetbrains.com/pycharm/).

## 11. Possíveis erros e soluções

| Mensagem / situação | Possível causa | Solução |
|---|---|---|
| `py` ou `python` não é reconhecido | Python não foi instalado ou não foi adicionado ao PATH. | Reinstale o Python marcando **Add Python to PATH**, ou utilize o caminho do executável instalado. No Windows, teste também `python` e `py`. |
| `can't open file 'pizzariaV2.py'` | O terminal está em outra pasta ou o arquivo tem outro nome. | Abra a pasta correta no VS Code e confira o nome com `dir` (Windows) ou `ls` (macOS/Linux). |
| `No module named sqlite3` | Instalação do Python incompleta ou distribuição personalizada sem o módulo. | Utilize uma distribuição oficial do Python que inclua `sqlite3`. O projeto não requer instalação via `pip` desse módulo. |
| Erro relacionado a `ON CONFLICT ... DO UPDATE` / sintaxe SQL | A biblioteca SQLite vinculada ao Python pode ser anterior à versão 3.24.0. | Verifique com `python -c "import sqlite3; print(sqlite3.sqlite_version)"` e utilize uma instalação do Python vinculada a SQLite 3.24.0 ou superior. |
| `sqlite3.Error` exibido pelo programa | O SQLite retornou um erro durante uma operação. | Leia a mensagem exibida, confira se a pasta permite gravação e se o arquivo `pizzaria.db` não está bloqueado ou danificado. Faça backup antes de qualquer intervenção no banco. |
| Produto não encontrado | O nome digitado não corresponde exatamente ao nome completo cadastrado; para pizzas, o tamanho também faz parte do nome. | Consulte o cardápio e informe, por exemplo, `Pizza de Frango (M)`. A comparação ignora diferenças entre maiúsculas/minúsculas e espaços excedentes. |
| Pagamento bloqueado | Não há caixa aberto, o pedido não existe, já foi pago, está cancelado ou não possui produtos. | Abra o caixa quando necessário e confira o número, o status e os itens do pedido. |
| Mesa indisponível ou com pedido ativo | A mesa não está disponível para a operação ou já possui pedido não encerrado. | Consulte as mesas e finalize ou cancele o pedido associado antes de tentar liberar a mesa. |
| Valor de entrada inválido | Foi digitado texto em vez de número ou valor fora do intervalo aceito. | Digite um número inteiro ou valor monetário no formato solicitado. Para dinheiro, o sistema aceita vírgula ou ponto decimal. |

**Comportamentos previstos pelo código:** opções inválidas no menu principal são informadas; funções de leitura repetem solicitações inválidas; pedidos pagos não podem ser cancelados sem estorno prévio; pagamentos exigem caixa aberto.  
**Possíveis problemas de ambiente:** falha de PATH, versão antiga do SQLite, falta de permissão de gravação ou arquivo de banco danificado dependem da configuração do computador e não indicam, por si só, um defeito na lógica do programa.

## 12. Considerações finais

O projeto **Pizzaria dos Irmãos** reúne, em uma aplicação Python de terminal, funcionalidades de pedidos, cardápio, mesas, pagamentos, caixa, delivery e relatório de vendas. Seu desenvolvimento aplica conceitos fundamentais de programação estruturada, modularização por funções, validação de entradas, tratamento de exceções e persistência de dados com SQLite.

A integração entre os módulos representa o principal desafio técnico do sistema, pois as operações compartilham informações: um pedido pode ocupar uma mesa, receber pagamento associado a um caixa, avançar de status e, no caso de delivery, ser acompanhado até a conclusão.

Como possibilidades de evolução apontadas na apresentação, ficam a criação de uma interface gráfica, o cadastro e a edição de produtos, relatórios mais detalhados e testes automatizados.

---

## Licença e uso

Não foi fornecida uma licença de distribuição para este projeto. Antes de publicar o repositório como software de uso público, a equipe deve definir e incluir um arquivo de licença, caso deseje estabelecer permissões formais de reutilização.
