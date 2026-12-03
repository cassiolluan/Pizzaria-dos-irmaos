# Pizzaria dos Irmãos

Sistema de gerenciamento de pedidos, mesas, pagamentos, caixa e delivery, desenvolvido em Python com persistência de dados em SQLite. O programa funciona em modo texto (terminal), permitindo registrar pedidos, acompanhar seu andamento, controlar operações financeiras e consultar relatórios de vendas.

> **Projeto acadêmico** — Disciplina: Coding · Turma: 2º período — manhã.

---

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

O **Pizzaria dos Irmãos** é um sistema de gerenciamento desenvolvido para centralizar operações comuns de uma pizzaria em uma aplicação de terminal.

O projeto busca solucionar dificuldades associadas ao controle manual e à dispersão de informações, como retrabalho, dificuldade para localizar pedidos, inconsistências nos pagamentos e problemas no acompanhamento das mesas e entregas.

Para isso, o sistema utiliza funções, estruturas condicionais, laços de repetição, validações de entrada e armazenamento persistente em um banco de dados SQLite.

A aplicação permite gerenciar pedidos, consultar produtos, controlar mesas, registrar pagamentos, acompanhar entregas, administrar o caixa, realizar estornos e gerar relatórios financeiros.

O sistema funciona por meio de menus interativos no terminal. Não possui interface gráfica nesta versão.

## 2. Integrantes da equipe

**Equipe:** Pizzaria dos Irmãos  
**Turma:** 2º período — manhã  
**Disciplina:** Coding

| Integrante | Responsabilidade |
|---|---|
| Cassio | README e GitHub |
| Caio Victor | Funções de menu e slides |
| João Pedro | Sistema de entrega e delivery |
| Nilson | Funções de caixa e pedido |
| Jim Allan | Testes e correções |

Todos os integrantes devem conhecer o funcionamento geral do projeto e suas principais funcionalidades.

## 3. Tecnologias utilizadas

| Tecnologia / recurso | Utilização no projeto |
|---|---|
| **Python** | Linguagem utilizada na implementação das regras, menus, validações e operações do sistema. |
| **SQLite** | Banco de dados relacional utilizado para armazenar produtos, mesas, pedidos, pagamentos, caixas e demais registros. |
| **`sqlite3`** | Módulo da biblioteca padrão do Python utilizado para conectar ao banco SQLite e executar comandos SQL. |
| **`decimal`** | Utilizado para representar e realizar cálculos monetários com maior precisão. |
| **`datetime`** | Utilizado para registrar datas e horários de operações. |
| **SQL** | Linguagem utilizada para criar tabelas, consultar registros, inserir dados e atualizar informações. |
| **Visual Studio Code** | Ambiente recomendado para editar e executar o código Python. |

### Bibliotecas utilizadas

O código utiliza exclusivamente módulos da biblioteca padrão do Python:

```python
import sqlite3
from decimal import Decimal, InvalidOperation
from datetime import datetime
```

Portanto, não é necessário instalar bibliotecas externas com `pip` para executar o programa.

## 4. Funcionalidades do sistema

### 4.1. Menu principal

Ao iniciar, o sistema prepara o banco de dados e apresenta um menu com opções numeradas de 0 a 17.

| Opção | Funcionalidade |
|---:|---|
| 1 | Sistema de caixa |
| 2 | Criar novo pedido |
| 3 | Consultar pedido |
| 4 | Listar todos os pedidos |
| 5 | Realizar pagamento |
| 6 | Atualizar status do pedido |
| 7 | Cancelar pedido |
| 8 | Mostrar cardápio |
| 9 | Mostrar mesas |
| 10 | Ocupar mesa |
| 11 | Liberar mesa |
| 12 | Reservar mesa |
| 13 | Listar entregas |
| 14 | Atualizar entrega |
| 15 | Relatório geral de vendas |
| 16 | Finalizar pedido |
| 17 | Estornar pedido pago |
| 0 | Sair do sistema |

Após executar uma funcionalidade, o sistema retorna ao menu principal, mantendo o ciclo de utilização até que o usuário escolha a opção `0`.

### 4.2. Sistema de pedidos

O gerenciamento de pedidos permite:

- Registrar o nome do cliente.
- Selecionar o tipo de atendimento: mesa, balcão ou delivery.
- Selecionar uma mesa entre as dez disponíveis.
- Verificar se já existe outro pedido ativo associado à mesa.
- Informar endereço de entrega, incluindo rua, número, bairro e complemento opcional.
- Adicionar produtos ao pedido.
- Informar a quantidade desejada.
- Somar quantidades quando um mesmo produto é adicionado novamente.
- Consultar os dados completos do pedido.

A taxa de entrega está definida no código como **R$ 9,00**.

Os pedidos ficam armazenados no banco de dados, permitindo consultas posteriores.

### 4.3. Cardápio e produtos

O sistema apresenta o cardápio organizado em três categorias:

- Pizzas.
- Sobremesas.
- Bebidas.

As pizzas possuem três tamanhos:

- P — Pequena.
- M — Média.
- G — Grande.

Para selecionar uma pizza, é necessário informar seu nome completo, incluindo o tamanho.

Exemplo:

```text
Pizza de Calabresa (M)
```

O programa também valida a existência do produto informado e apresenta uma mensagem quando não encontra o item.

O cardápio inicial é cadastrado automaticamente quando a tabela de produtos está vazia.

**Observação:** nesta versão, o menu permite consultar e selecionar produtos, mas não oferece funcionalidades para cadastrar, editar ou excluir produtos.

### 4.4. Consultas de pedidos

O sistema permite:

- Consultar um pedido pelo número de identificação.
- Listar todos os pedidos cadastrados.
- Visualizar os dados do cliente.
- Consultar os produtos e suas quantidades.
- Visualizar subtotais e valor total.
- Conferir a taxa de entrega.
- Verificar a situação do pagamento.
- Consultar cortesias registradas.

### 4.5. Sistema de pagamentos

O módulo de pagamentos permite registrar operações utilizando três formas:

- Dinheiro.
- Pix.
- Cartão.

Antes de iniciar um pagamento, o sistema verifica se existe um caixa aberto.

Também realiza validações para impedir pagamentos de pedidos inexistentes, já pagos, cancelados ou sem produtos cadastrados.

**Pagamento em dinheiro:**

1. O sistema apresenta o total do pedido.
2. Solicita o valor recebido.
3. Verifica se o valor é suficiente.
4. Calcula o troco.
5. Verifica a disponibilidade de dinheiro físico no caixa.
6. Solicita confirmação do recebimento.
7. Registra o pagamento no banco de dados.

**Tratamento da falta de troco:**

Quando o caixa não possui dinheiro físico suficiente para devolver o troco, o sistema oferece uma cortesia:

- Troco inferior a R$ 10,00: refrigerante.
- Troco igual ou superior a R$ 10,00: pizza de calabresa.

A cortesia é registrada separadamente dos produtos cobrados, sem alterar o valor total do pedido.

### 4.6. Atualização de status e cancelamento

O sistema acompanha o andamento dos pedidos por meio dos seguintes status:

| Status | Significado |
|---|---|
| `aberto` | Pedido criado. |
| `em_preparo` | Pedido em preparação. |
| `pronto` | Pedido pronto. |
| `entregue` | Pedido entregue. |
| `finalizado` | Pedido encerrado após a confirmação da finalização. |
| `cancelado` | Pedido cancelado. |

O fluxo de atualização normalmente segue:

```text
Aberto → Em preparo → Pronto → Entregue
```

No caso de delivery, quando o pedido está pronto, o sistema pergunta se o entregador saiu. Quando confirmado, registra essa informação e apresenta a situação como "Saiu para entrega".

**Cancelamento de pedidos:**

- Solicita o número do pedido.
- Verifica se o pedido pode ser cancelado.
- Solicita confirmação do usuário.
- Atualiza o status para `cancelado`.
- Libera a mesa associada, quando aplicável.

Pedidos pagos não podem ser cancelados diretamente: é necessário registrar o estorno primeiro.

### 4.7. Finalização de pedidos

A opção 16 permite finalizar um pedido que já recebeu pagamento.

O sistema:

1. Solicita o número do pedido.
2. Verifica se o pedido existe.
3. Confere se ele já está encerrado.
4. Verifica se o pagamento foi registrado.
5. Solicita confirmação da finalização.
6. Atualiza o status para `finalizado`.
7. Libera a mesa associada, quando aplicável.

Pedidos sem pagamento não podem ser finalizados.

### 4.8. Estorno de pedidos pagos

A opção 17 permite registrar o estorno de um pedido que já foi pago.

O processo inclui:

1. Solicitação do número do pedido.
2. Verificação da existência do pedido.
3. Confirmação de que o pagamento foi registrado.
4. Verificação de que ainda não existe um estorno associado.
5. Consulta do valor e da forma de pagamento.
6. Apresentação dos dados para conferência.
7. Confirmação de que a devolução foi realizada.
8. Registro do estorno no banco de dados.
9. Atualização do pedido para `cancelado`.
10. Liberação da mesa associada, quando aplicável.

O sistema também impede o registro de mais de um estorno para o mesmo pedido.

**Importante:** o programa registra o estorno no banco de dados, mas não realiza automaticamente transferências, devoluções via Pix ou operações em instituições financeiras. A devolução efetiva precisa ser realizada externamente e confirmada pelo usuário.

### 4.9. Sistema de mesas

O sistema inicializa dez mesas e permite:

- Consultar a situação das mesas.
- Ocupar uma mesa.
- Reservar uma mesa.
- Liberar uma mesa.

Antes de realizar essas operações, o programa verifica a disponibilidade da mesa e a existência de pedidos ativos associados.

Uma mesa vinculada a um pedido em andamento não pode ser liberada até que o pedido seja encerrado ou cancelado.

### 4.10. Sistema de caixa

O módulo de caixa possui um submenu próprio, com cinco funcionalidades:

| Opção | Funcionalidade |
|---:|---|
| 1 | Abrir caixa |
| 2 | Consultar resumo do caixa |
| 3 | Registrar entrada ou retirada |
| 4 | Fechar caixa |
| 5 | Consultar histórico de caixas |
| 0 | Voltar ao menu principal |

**Abertura de caixa:** solicita o valor inicial em dinheiro e registra a data e o horário da abertura. Não permite abrir outro caixa enquanto houver um aberto.

**Resumo financeiro:** apresenta:

- Vendas em dinheiro.
- Vendas em Pix.
- Vendas em cartão.
- Faturamento.
- Quantidade de pedidos pagos.
- Entradas extras.
- Retiradas.
- Dinheiro físico disponível.

**Movimentações:** permite registrar entradas e retiradas, exigindo valor positivo e descrição do motivo. O sistema verifica se existe dinheiro físico suficiente antes de permitir uma retirada.

**Fechamento:** apresenta os valores registrados, solicita a quantia de dinheiro efetivamente contada e calcula a diferença entre o valor esperado e o valor informado. O fechamento exige confirmação.

**Histórico:** permite consultar caixas anteriores, incluindo datas, valores, faturamento, quantidade de pedidos e diferenças registradas.

Os valores do caixa consideram os pagamentos em dinheiro, os trocos, as movimentações e os estornos registrados.

### 4.11. Delivery

O módulo de delivery permite:

- Listar entregas pendentes.
- Consultar número do pedido.
- Visualizar nome do cliente.
- Consultar endereço de entrega.
- Verificar situação do pedido.
- Conferir situação do pagamento.
- Atualizar o andamento da entrega.

O sistema utiliza uma tabela específica para identificar os pedidos pertencentes ao fluxo de delivery.

Pedidos entregues, finalizados ou cancelados deixam de aparecer na listagem de entregas pendentes.

### 4.12. Relatório geral de vendas

A opção 15 apresenta um relatório consolidado das operações financeiras.

O relatório contém:

- Quantidade de pedidos pagos.
- Quantidade de pedidos aguardando pagamento.
- Faturamento líquido.
- Total de estornos.
- Valores recebidos em dinheiro.
- Valores recebidos em Pix.
- Valores recebidos em cartão.

Os valores dos estornos são descontados dos totais correspondentes, permitindo visualizar o faturamento líquido registrado pelo sistema.

---

## 5. Estrutura e funcionamento do código

### 5.1. Organização do código

O projeto está organizado em um arquivo principal Python, responsável por executar as funções e controlar os módulos do sistema.

O código utiliza funções para separar responsabilidades, facilitar a manutenção e organizar o funcionamento da aplicação.

### 5.2. Estrutura de arquivos

A estrutura recomendada para o repositório é:

```text
pizzaria-dos-irmaos/
│
├── import sqlite3.py
├── pizzaria.db
├── README.md
│
└── assets/
    ├── fluxogramas/
    └── prints/
```

**Observações:**

- `import sqlite3.py`: arquivo principal do programa.
- `pizzaria.db`: banco de dados criado automaticamente durante a execução.
- `README.md`: documentação do projeto.
- `assets/fluxogramas/`: diagramas que representam o funcionamento do sistema.
- `assets/prints/`: capturas de tela das funcionalidades.

O arquivo `pizzaria.db` não precisa existir antes da primeira execução.

### 5.3. Banco de dados SQLite

O sistema utiliza SQLite para armazenar informações de maneira persistente.

A função `conectar()` estabelece a conexão com o banco de dados e ativa a verificação de chaves estrangeiras.

A função `criar_tabelas()` verifica e prepara a estrutura do banco, cria as tabelas necessárias, adiciona determinadas colunas ausentes em versões anteriores e insere os dados iniciais.

O banco de dados possui as seguintes tabelas:

| Tabela | Finalidade |
|---|---|
| `produtos` | Armazena nome, categoria, tamanho e preço dos produtos. |
| `mesas` | Armazena o número e a situação das mesas. |
| `pedidos` | Armazena clientes, modalidade, endereço, status e informações de pagamento. |
| `itens_pedido` | Registra os produtos e as quantidades associados aos pedidos. |
| `entregas` | Identifica os pedidos que pertencem ao módulo de delivery. |
| `caixas` | Armazena abertura, fechamento, valores e totais financeiros. |
| `movimentacoes_caixa` | Registra entradas e retiradas de dinheiro. |
| `cortesias_pedido` | Armazena cortesias concedidas aos clientes. |
| `estornos_pedido` | Registra estornos de pagamentos realizados. |

As tabelas utilizam chaves primárias e relacionamentos por chaves estrangeiras para manter a relação entre os registros.

### 5.4. Funções principais

O código está dividido em grupos funcionais:

| Grupo | Principais funções | Responsabilidade |
|---|---|---|
| Banco de dados | `conectar()`, `adicionar_coluna()`, `criar_tabelas()` | Conectar ao SQLite e preparar as tabelas. |
| Funções auxiliares | `normalizar()`, `dinheiro()`, `ler_inteiro()`, `ler_texto()`, `ler_opcao()`, `ler_sim_nao()`, `ler_dinheiro()` | Validar entradas e formatar informações. |
| Caixa | `abrir_caixa()`, `mostrar_resumo_caixa()`, `movimentar_caixa()`, `fechar_caixa()`, `historico_caixas()` | Controlar as operações financeiras. |
| Cardápio | `mostrar_cardapio()`, `selecionar_produto()` | Exibir e localizar produtos. |
| Mesas | `mostrar_mesas()`, `ocupar_mesa()`, `reservar_mesa()`, `liberar_mesa()` | Gerenciar a disponibilidade das mesas. |
| Pedidos | `criar_pedido()`, `calcular_total()`, `mostrar_pedido()`, `listar_pedidos()`, `consultar_pedido()` | Criar, calcular e consultar pedidos. |
| Pagamentos | `finalizar_pagamento()` | Registrar pagamentos e validar as condições necessárias. |
| Status e cancelamento | `atualizar_status_pedido()`, `atualizar_status()`, `cancelar_pedido()` | Controlar o andamento e o cancelamento dos pedidos. |
| Finalização e estorno | `finalizar_pedido()`, `realizar_estorno()` | Encerrar pedidos pagos e registrar devoluções. |
| Delivery | `listar_entregas()`, `atualizar_entrega()` | Consultar e atualizar entregas. |
| Relatórios | `relatorio_vendas()` | Consolidar informações financeiras. |
| Navegação | `menu_caixa()`, `menu_principal()` | Controlar os menus e a navegação do programa. |

### 5.5. Fluxo de execução

O funcionamento geral do programa segue uma sequência:

1. Inicialização do programa.
2. Preparação e conexão com o banco SQLite.
3. Criação ou verificação das tabelas.
4. Cadastro das dez mesas iniciais.
5. Inserção do cardápio inicial, caso não existam produtos cadastrados.
6. Exibição do menu principal.
7. Seleção da funcionalidade desejada.
8. Solicitação e validação dos dados.
9. Processamento da operação.
10. Registro ou atualização das informações no banco.
11. Retorno ao menu principal.

O ciclo continua até que o usuário selecione a opção `0`.

### 5.6. Conceitos de programação utilizados

O desenvolvimento do sistema aplica diferentes conceitos fundamentais de programação:

| Conceito | Aplicação |
|---|---|
| Variáveis | Armazenamento temporário de informações. |
| Funções | Separação das responsabilidades do sistema. |
| Condicionais (`if`, `elif`, `else`) | Tomada de decisões e validação de condições. |
| Laços (`while`, `for`) | Repetição de menus e processamento de dados. |
| Listas e tuplas | Organização e manipulação de informações. |
| Dicionários | Associação de opções e valores. |
| Tratamento de exceções (`try`, `except`) | Tratamento de entradas inválidas e erros do banco. |
| SQL | Manipulação dos dados armazenados no SQLite. |
| Modularização | Organização do programa em funções e módulos lógicos. |

---

## 6. Fluxogramas

O projeto possui fluxogramas que representam o funcionamento geral e os processos internos do sistema.

Os diagramas foram desenvolvidos para documentar as etapas, decisões, validações e operações realizadas durante a execução do programa.

Os fluxogramas específicos contemplam:

1. Visão geral do sistema.
2. Criação de pedidos.
3. Realização de pagamentos.
4. Atualização de status e cancelamento.
5. Sistema de caixa.
6. Gerenciamento de mesas.
7. Sistema de delivery.
8. Consultas, cardápio e relatórios.

A divisão em diagramas específicos facilita a compreensão da lógica de cada funcionalidade, evitando que todas as operações sejam representadas em um único fluxograma extenso.

Os fluxogramas devem ser disponibilizados no repositório, preferencialmente na pasta `assets/fluxogramas/`.

---

## 7. Demonstração do sistema

A demonstração permite visualizar o funcionamento das principais operações da aplicação.

Entre as funcionalidades que podem ser apresentadas estão:

- Menu principal.
- Criação de pedidos.
- Seleção de produtos.
- Consulta detalhada de pedidos.
- Atualização de status.
- Cancelamento de pedidos.
- Validação de produtos inexistentes.
- Registro de pagamentos.
- Controle de caixa.
- Acompanhamento de entregas.
- Finalização de pedidos.
- Registro de estornos.
- Relatório geral de vendas.

As capturas de tela devem ser organizadas na pasta `assets/prints/`.

---

## 8. Pré-requisitos

Para executar o sistema, são necessários:

- **Python 3:** instalação do interpretador Python.
- **SQLite:** utilizado por meio do módulo `sqlite3`, já incluído na biblioteca padrão do Python.
- **Terminal:** Prompt de Comando, PowerShell ou terminal integrado do VS Code.
- **Editor de código (opcional):** Visual Studio Code ou outro editor compatível.

A biblioteca SQLite vinculada ao Python precisa ser da versão **3.24.0 ou superior**, devido à utilização do comando SQL `ON CONFLICT ... DO UPDATE`.

Não é necessário instalar bibliotecas externas.

Para verificar a instalação do Python:

```bash
python --version
```

Para verificar a versão do SQLite:

```bash
python -c "import sqlite3; print(sqlite3.sqlite_version)"
```

No Windows, também é possível utilizar o comando `py` no lugar de `python`.

---

## 9. Tutorial de instalação e execução

### 9.1. Instalar o Python

1. Acesse o site oficial: https://www.python.org/downloads/
2. Baixe uma versão estável do Python 3.
3. Execute o instalador.
4. No Windows, marque a opção **Add Python to PATH**, se disponível.
5. Conclua a instalação.

Abra o terminal e verifique:

```powershell
py --version
```

Se o comando não funcionar, tente:

```powershell
python --version
```

### 9.2. Instalar o Visual Studio Code

1. Acesse https://code.visualstudio.com/.
2. Baixe o instalador correspondente ao sistema operacional.
3. Execute o instalador.
4. Abra o Visual Studio Code.

### 9.3. Preparar a pasta do projeto

1. Crie uma pasta chamada `pizzaria-dos-irmaos`.
2. Coloque o arquivo `import sqlite3.py` dentro dela.
3. Coloque também o `README.md`.
4. Se disponíveis, adicione as pastas `assets/fluxogramas/` e `assets/prints/`.

A estrutura mínima para execução é:

```text
pizzaria-dos-irmaos/
├── import sqlite3.py
└── README.md
```

### 9.4. Instalar a extensão Python no VS Code

1. Abra o VS Code.
2. Acesse a área de extensões com `Ctrl + Shift + X`.
3. Pesquise por **Python**.
4. Instale a extensão publicada pela Microsoft.
5. Pressione `Ctrl + Shift + P`.
6. Pesquise por **Python: Select Interpreter**.
7. Selecione a instalação do Python.

### 9.5. Abrir a pasta do projeto

No VS Code:

1. Clique em **Arquivo > Abrir Pasta**.
2. Selecione a pasta `pizzaria-dos-irmaos`.
3. Confira se o arquivo Python está presente.

### 9.6. Executar o sistema

Abra o terminal integrado pelo menu:

**Terminal > Novo Terminal**

No Windows, execute:

```powershell
py "import sqlite3.py"
```

Se o comando `py` não estiver disponível:

```powershell
python "import sqlite3.py"
```

No macOS ou Linux:

```bash
python3 "import sqlite3.py"
```

**Atenção:** como o nome do arquivo contém um espaço, é importante manter as aspas no comando de execução.

### 9.7. Utilizar o programa

Após iniciar:

1. O programa prepara o banco de dados.
2. O menu principal é exibido.
3. Digite o número da funcionalidade desejada.
4. Informe os dados solicitados.
5. Acompanhe as mensagens e os resultados apresentados.
6. Para sair, selecione a opção `0`.

Para realizar pagamentos, é necessário abrir o caixa primeiro.

### 9.8. Banco de dados

Na primeira execução, o sistema cria automaticamente o arquivo:

```text
pizzaria.db
```

Esse arquivo armazena as informações cadastradas durante a utilização do programa.

Nas execuções seguintes, o sistema reutiliza o banco existente, preservando os registros.

**Recomendação:** mantenha cópias de segurança do arquivo `pizzaria.db` caso precise preservar os dados cadastrados.

---

## 10. Outras alternativas de execução

Além do Visual Studio Code, o programa pode ser executado em outros ambientes que possuam Python instalado.

| Ferramenta | Como executar |
|---|---|
| **IDLE** | Abra o arquivo Python e selecione Run > Run Module ou pressione `F5`. |
| **Thonny** | Abra o arquivo e clique em Run. |
| **PyCharm** | Abra a pasta do projeto, configure o interpretador Python e execute o arquivo principal. |
| **Terminal** | Acesse a pasta do projeto e execute o comando correspondente ao sistema operacional. |

Links oficiais:

- Python / IDLE: https://www.python.org/
- Thonny: https://thonny.org/
- PyCharm: https://www.jetbrains.com/pycharm/

---

## 11. Possíveis erros e soluções

| Mensagem / situação | Possível causa | Solução |
|---|---|---|
| `py` ou `python` não é reconhecido | Python não instalado ou não configurado no PATH. | Verifique a instalação e configure o PATH. |
| Arquivo não encontrado | Terminal aberto em uma pasta diferente da localização do código. | Abra a pasta correta e confira o nome do arquivo. |
| Erro relacionado a `ON CONFLICT ... DO UPDATE` | Versão do SQLite anterior à 3.24.0. | Atualize a instalação do Python ou utilize uma versão compatível do SQLite. |
| `sqlite3.Error` | Problema durante uma operação no banco de dados. | Confira a mensagem, as permissões da pasta e a integridade do banco. |
| Produto não encontrado | Nome informado diferente do cadastrado ou tamanho não especificado. | Consulte o cardápio e informe o nome completo do produto. |
| Pagamento bloqueado | Caixa fechado, pedido inexistente, cancelado, já pago ou sem produtos. | Confira as condições do pedido e abra o caixa quando necessário. |
| Mesa indisponível | Mesa ocupada, reservada ou associada a pedido ativo. | Consulte a situação da mesa e verifique o pedido associado. |
| Valor inválido | Entrada incompatível com o formato solicitado. | Informe um número ou valor monetário válido. |
| Pedido pago não pode ser cancelado | O sistema exige o registro do estorno antes do cancelamento. | Utilize a opção 17 e siga as confirmações solicitadas. |
| Pedido não pode ser finalizado | Pedido inexistente, já encerrado ou sem pagamento. | Confira o número, o status e a situação do pagamento. |

**Importante:** não exclua o arquivo `pizzaria.db` sem fazer uma cópia de segurança, pois ele contém os registros persistidos do sistema.

---

## 12. Considerações finais

O projeto **Pizzaria dos Irmãos** reúne, em uma aplicação desenvolvida em Python, funcionalidades essenciais para o gerenciamento de uma pizzaria.

Durante seu desenvolvimento, foram aplicados conceitos fundamentais de programação, como funções, condicionais, laços de repetição, validações, tratamento de exceções, manipulação de dados e integração com banco de dados relacional.

Um dos principais desafios foi integrar os diferentes módulos, garantindo que pedidos, pagamentos, mesas, delivery e caixa compartilhassem informações de maneira organizada.

A utilização do SQLite possibilitou armazenar os dados de forma persistente, enquanto a modularização por funções contribuiu para organizar a estrutura do código.

Como possibilidades de evolução, destacam-se:

- Desenvolvimento de uma interface gráfica.
- Cadastro, edição e exclusão de produtos.
- Ampliação dos relatórios financeiros.
- Implementação de testes automatizados.
- Melhorias na experiência de utilização.

O desenvolvimento do sistema proporcionou a aplicação prática dos conteúdos estudados, demonstrando como diferentes conceitos de programação podem ser integrados para solucionar um problema real.

---

## Licença e uso

Este projeto foi desenvolvido para fins acadêmicos na disciplina de Coding.

Não foi definida uma licença de distribuição para o projeto. Caso a equipe deseje estabelecer permissões formais de reutilização e redistribuição, deverá adicionar um arquivo de licença ao repositório.
