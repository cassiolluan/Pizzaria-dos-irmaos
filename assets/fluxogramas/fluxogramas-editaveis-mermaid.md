# Sistema de Pizzaria — Fluxogramas

Diagramas derivados da leitura integral de `pizzariaV2.py` (1.604 linhas).
Os rótulos refletem o comportamento implementado, inclusive particularidades do código.

## 01 · VISÃO GERAL DO SISTEMA
```mermaid
flowchart TD
    start([Início: execução do arquivo])
    guard{__name__ == '__main__'?}
    menu[menu_principal()]
    db[(criar_tabelas(): conecta SQLite; cria tabelas; migra colunas; recupera nomes; cria 10 mesas; carrega cardápio se vazio)]
    show[/Exibe menu principal (opções 0–15)/]
    choice{Opção informada?}
    cash[1 · Sistema de caixa → menu_caixa()]
    new[2 · Criar pedido → criar_pedido()]
    one[3 · Consultar pedido → consultar_pedido()]
    all[4 · Listar pedidos → listar_pedidos()]
    pay[5 · Pagamento → finalizar_pagamento()]
    status[6 · Atualizar status → atualizar_status()]
    cancel[7 · Cancelar pedido → cancelar_pedido()]
    catalog[8 · Mostrar cardápio → mostrar_cardapio()]
    tables[9 · Mostrar mesas → mostrar_mesas()]
    occupy[10 · Ocupar mesa → ocupar_mesa()]
    release[11 · Liberar mesa → liberar_mesa()]
    reserve[12 · Reservar mesa → reservar_mesa()]
    deliveries[13 · Listar entregas → listar_entregas()]
    delivery[14 · Atualizar entrega → atualizar_entrega()]
    report[15 · Relatório geral → relatorio_vendas()]
    exit([0 · Mensagem de despedida; encerra loop])
    invalid[Opção inválida: informa erro]
    interrupt[KeyboardInterrupt: informa encerramento pelo usuário]
    sqlerr[sqlite3.Error: exibe erro do banco]
    end([Fim do programa])
    start --> guard
    guard -->|"SIM"| menu
    menu --> db
    db --> show
    show --> choice
    choice -->|"1"| cash
    choice -->|"2"| new
    choice -->|"3"| one
    choice -->|"4"| all
    choice -->|"5"| pay
    choice -->|"6"| status
    choice -->|"7"| cancel
    choice -->|"8"| catalog
    choice -->|"9"| tables
    choice -->|"10"| occupy
    choice -->|"11"| release
    choice -->|"12"| reserve
    choice -->|"13"| deliveries
    choice -->|"14"| delivery
    choice -->|"15"| report
    choice -->|"0"| exit
    choice -->|"Outra"| invalid
    cash -->|"retorna ao menu"| show
    new -->|"retorna ao menu"| show
    one -->|"retorna ao menu"| show
    all -->|"retorna ao menu"| show
    pay -->|"retorna ao menu"| show
    status -->|"retorna ao menu"| show
    cancel -->|"retorna ao menu"| show
    catalog -->|"retorna ao menu"| show
    tables -->|"retorna ao menu"| show
    occupy -->|"retorna ao menu"| show
    release -->|"retorna ao menu"| show
    reserve -->|"retorna ao menu"| show
    deliveries -->|"retorna ao menu"| show
    delivery -->|"retorna ao menu"| show
    report -->|"retorna ao menu"| show
    invalid --> show
    exit --> end
    guard -->|"NÃO"| end
    menu -->|"Ctrl+C"| interrupt
    menu -->|"erro SQLite"| sqlerr
    interrupt --> end
    sqlerr --> end
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class start start;
    class guard decision;
    class menu process;
    class db db;
    class show io;
    class choice decision;
    class cash process;
    class new process;
    class one process;
    class all process;
    class pay process;
    class status process;
    class cancel process;
    class catalog process;
    class tables process;
    class occupy process;
    class release process;
    class reserve process;
    class deliveries process;
    class delivery process;
    class report process;
    class exit end;
    class invalid error;
    class interrupt error;
    class sqlerr error;
    class end end;
```

## 02 · CRIAÇÃO DE PEDIDOS
```mermaid
flowchart TD
    s([Início: criar_pedido()])
    name[/Solicita nome do cliente (ler_texto: não vazio)/]
    kind[/Escolhe: 1 Mesa · 2 Balcão · 3 Delivery/]
    valid{Opção válida?}
    mesa[Tipo interno = balcao; mostra mesas; solicita mesa 1–10]
    mstatus{Status da mesa em Disponivel / Reservada / Ocupada?}
    active{Existe pedido na mesa com status diferente de entregue/cancelado?}
    busy[Informa mesa indisponível ou pedido ativo; retorna sem criar]
    occupy[(Atualiza mesa para Ocupada)]
    counter[Tipo interno = balcao; sem mesa]
    address[/Tipo = entrega; solicita rua, número e bairro (não vazios); complemento opcional/]
    fee[Monta endereço; taxa_entrega = R$ 9,00]
    insert[(INSERT pedidos; captura lastrowid; se delivery, INSERT entregas)]
    created[/Exibe número do pedido, mesa/endereço e taxa quando aplicável/]
    menu[Loop: exibe cardápio por categoria e lê nome completo normalizado]
    found{Produto encontrado por nome completo (inclui tamanho)?}
    retry[Informa produto não encontrado; tenta selecionar novamente]
    qty[/Solicita quantidade inteira entre 1 e 999/]
    item[(INSERT itens_pedido; conflito (pedido_id, produto_id) soma quantidade)]
    again{Deseja adicionar outro produto? S/N}
    finish[Pedido finalizado; mostrar_pedido(pedido_id)]
    e([Retorna ao menu principal])
    s --> name
    name --> kind
    kind --> valid
    valid -->|"1"| mesa
    valid -->|"2"| counter
    valid -->|"3"| address
    valid -->|"inválida"| busy
    mesa --> mstatus
    mstatus -->|"SIM"| active
    mstatus -->|"NÃO"| busy
    active -->|"NÃO"| occupy
    active -->|"SIM"| busy
    occupy --> insert
    counter --> insert
    address --> fee
    fee --> insert
    insert --> created
    created --> menu
    menu --> found
    found -->|"NÃO"| retry
    retry --> menu
    found -->|"SIM"| qty
    qty --> item
    item --> again
    again -->|"SIM"| menu
    again -->|"NÃO"| finish
    finish --> e
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class s start;
    class name io;
    class kind io;
    class valid decision;
    class mesa process;
    class mstatus decision;
    class active decision;
    class busy error;
    class occupy db;
    class counter process;
    class address io;
    class fee process;
    class insert db;
    class created io;
    class menu process;
    class found decision;
    class retry error;
    class qty io;
    class item db;
    class again decision;
    class finish success;
    class e end;
```

## 03 · REALIZAÇÃO DE PAGAMENTOS
```mermaid
flowchart TD
    s([Início: finalizar_pagamento()])
    cash{exigir_caixa(): existe caixa aberto?}
    no_cash[Informa que não há caixa; interrompe]
    id[/Solicita número do pedido/]
    exists{Pedido existe?}
    no[Pedido não encontrado; interrompe]
    paid{Já está pago?}
    paiderr[Informa pedido já pago; interrompe]
    cancel{Status = cancelado?}
    cancelerr[Pedido cancelado não pode ser pago; interrompe]
    items{Quantidade de itens > 0?}
    empty[Solicita adicionar produtos; interrompe]
    show[Mostra pedido; calcula total = soma (quantidade × preço) + taxa de entrega]
    method[/Escolhe forma: Dinheiro / Pix / Cartão (ler_opcao)/]
    money{Dinheiro?}
    received[/Lê valor recebido (decimal >= 0)/]
    enough{Recebido >= total?}
    repeat[Informa dinheiro insuficiente; solicita novamente]
    change[Calcula troco = recebido − total; calcula dinheiro físico disponível]
    short{Troco > 0 e dinheiro disponível < troco?}
    gift[Define cortesia: troco < R$10 → Refrigerante; caso contrário → Pizza de Calabresa; troco vira zero]
    noncash[Pix/Cartão: recebido = total; troco = 0]
    confirm{Confirmação: pagamento recebido? S/N}
    stop[Não confirma: pagamento não registrado; retorna]
    giftreg[(Se houver cortesia pendente, INSERT em cortesias_pedido)]
    update[(UPDATE pedidos: pagamento, pago=1, valor_pago, valor_total, valor_recebido, troco, caixa_id)]
    ok[Exibe pagamento registrado; em dinheiro também recebido e troco]
    e([Fim da rotina])
    s --> cash
    cash -->|"NÃO"| no_cash
    cash -->|"SIM"| id
    id --> exists
    exists -->|"NÃO"| no
    exists -->|"SIM"| paid
    paid -->|"SIM"| paiderr
    paid -->|"NÃO"| cancel
    cancel -->|"SIM"| cancelerr
    cancel -->|"NÃO"| items
    items -->|"NÃO"| empty
    items -->|"SIM"| show
    show --> method
    method --> money
    money -->|"Dinheiro"| received
    money -->|"Pix/Cartão"| noncash
    received --> enough
    enough -->|"NÃO"| repeat
    repeat --> received
    enough -->|"SIM"| change
    change --> short
    short -->|"SIM"| gift
    short -->|"NÃO"| confirm
    gift --> confirm
    noncash --> confirm
    confirm -->|"NÃO"| stop
    confirm -->|"SIM"| giftreg
    giftreg -->|"sem cortesia: segue direto"| update
    update --> ok
    ok --> e
    no_cash --> e
    no --> e
    paiderr --> e
    cancelerr --> e
    empty --> e
    stop --> e
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class s start;
    class cash decision;
    class no_cash error;
    class id io;
    class exists decision;
    class no error;
    class paid decision;
    class paiderr error;
    class cancel decision;
    class cancelerr error;
    class items decision;
    class empty error;
    class show process;
    class method io;
    class money decision;
    class received io;
    class enough decision;
    class repeat error;
    class change process;
    class short decision;
    class gift process;
    class noncash process;
    class confirm decision;
    class stop error;
    class giftreg db;
    class update db;
    class ok success;
    class e end;
```

## 04 · ATUALIZAÇÃO DE STATUS E CANCELAMENTO
```mermaid
flowchart TD
    s([Início: atualizar_status() → informa ID])
    lookup[(SELECT pedido: tipo, status, mesa_id, saiu_entrega)]
    exists{Pedido existe?}
    missing[Informa não encontrado; retorna]
    closed{Status entregue ou cancelado?}
    closederr[Informa pedido encerrado; retorna]
    open{Status aberto?}
    prep[Define em_preparo]
    preparing{Status em_preparo?}
    ready[Define pronto]
    delivery{Status pronto + tipo entrega + ainda não saiu?}
    confirm{Pergunta se entregador saiu?}
    noconfirm[Não: interrompe sem alteração]
    depart[(SIM: UPDATE saiu_entrega=1; mantém status pronto; retorna)]
    deliver[Demais pedidos prontos: define entregue]
    unknown[Status não reconhecido; retorna]
    statusdb[(UPDATE pedidos.status = novo_status)]
    table{Novo status entregue e há mesa?}
    release[(UPDATE mesas.status = Disponivel)]
    show[Exibe novo status]
    cs([Início: cancelar_pedido(); solicita ID])
    clook[(SELECT status, mesa_id, pago)]
    cexists{Pedido existe?}
    cmissing[Informa não encontrado]
    cclosed{Status entregue ou cancelado?}
    cclosederr[Não é possível cancelar]
    cpay{Pedido pago?}
    cpayerr[Exige estorno antes de cancelar; interrompe]
    cconfirm{Confirma cancelamento? S/N}
    cno[Não: interrompe sem alteração]
    cupdate[(UPDATE pedidos.status='cancelado')]
    ctable{Possui mesa?}
    crelease[(UPDATE mesa para Disponivel)]
    cok[Informa cancelamento concluído]
    e([Retorno ao menu / fim da rotina])
    s --> lookup
    lookup --> exists
    exists -->|"NÃO"| missing
    exists -->|"SIM"| closed
    closed -->|"SIM"| closederr
    closed -->|"NÃO"| open
    open -->|"SIM"| prep
    open -->|"NÃO"| preparing
    preparing -->|"SIM"| ready
    preparing -->|"NÃO"| delivery
    delivery -->|"SIM"| confirm
    delivery -->|"NÃO"| deliver
    confirm -->|"NÃO"| noconfirm
    confirm -->|"SIM"| depart
    depart --> e
    prep --> statusdb
    ready --> statusdb
    deliver --> statusdb
    statusdb --> table
    table -->|"SIM"| release
    table -->|"NÃO"| show
    release --> show
    show --> e
    missing --> e
    closederr --> e
    noconfirm --> e
    unknown --> e
    cs --> clook
    clook --> cexists
    cexists -->|"NÃO"| cmissing
    cexists -->|"SIM"| cclosed
    cclosed -->|"SIM"| cclosederr
    cclosed -->|"NÃO"| cpay
    cpay -->|"SIM"| cpayerr
    cpay -->|"NÃO"| cconfirm
    cconfirm -->|"NÃO"| cno
    cconfirm -->|"SIM"| cupdate
    cupdate --> ctable
    ctable -->|"SIM"| crelease
    ctable -->|"NÃO"| cok
    crelease --> cok
    cok --> e
    cmissing --> e
    cclosederr --> e
    cpayerr --> e
    cno --> e
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class s start;
    class lookup db;
    class exists decision;
    class missing error;
    class closed decision;
    class closederr error;
    class open decision;
    class prep process;
    class preparing decision;
    class ready process;
    class delivery decision;
    class confirm decision;
    class noconfirm error;
    class depart db;
    class deliver process;
    class unknown error;
    class statusdb db;
    class table decision;
    class release db;
    class show success;
    class cs start;
    class clook db;
    class cexists decision;
    class cmissing error;
    class cclosed decision;
    class cclosederr error;
    class cpay decision;
    class cpayerr error;
    class cconfirm decision;
    class cno error;
    class cupdate db;
    class ctable decision;
    class crelease db;
    class cok success;
    class e end;
```

## 05 · SISTEMA DE CAIXA
```mermaid
flowchart TD
    s([menu_caixa(): loop de opções 1–5 ou 0])
    choice{Opção selecionada?}
    open{1 · abrir_caixa(): já existe caixa aberto?}
    openerr[Informa que já existe; não abre]
    initial[/Lê dinheiro inicial (decimal válido >= 0)/]
    insert[(INSERT caixas (abertura, valor_inicial); status padrão aberto)]
    summary{2 · mostrar_resumo_caixa(): existe caixa aberto?}
    sumerr[Informa ausência de caixa]
    calc[calcular_resumo_caixa: vendas pagas por forma + quantidade; entradas e retiradas]
    physical[calcular_dinheiro_fisico: inicial + (recebido−troco em dinheiro) + entradas − retiradas]
    display[/Exibe vendas, faturamento, movimentações e dinheiro físico/]
    move{3 · movimentar_caixa(): caixa aberto?}
    moveerr[Solicita abrir caixa; interrompe]
    movetype[/Escolhe Entrada ou Retirada/]
    value{Lê valor; precisa ser > 0}
    retire{Se retirada: valor <= dinheiro físico disponível?}
    invalid[Valor inválido ou saldo insuficiente; repete leitura]
    reason[(Solicita motivo não vazio; INSERT movimentacoes_caixa)]
    close{4 · fechar_caixa(): existe caixa aberto?}
    closeerr[Informa ausência; interrompe]
    closecalc[Calcula resumo e dinheiro físico; exibe conferência]
    count[/Lê dinheiro contado; calcula diferença contado − esperado/]
    diff{Diferença positiva, negativa ou zero?}
    diffout[/Exibe sobra / falta / caixa conferido/]
    confirm{Confirma fechamento S/N?}
    abort[Não: informa fechamento cancelado]
    closeupd[(UPDATE caixas: fechamento, valor_final, totais por forma, qtd, diferença, status=fechado)]
    closeok[Caixa fechado; relatório salvo]
    history[(5 · historico_caixas(): SELECT caixas por ID desc)]
    has{Há registros?}
    none[/Informa nenhum caixa registrado/]
    loop[/Percorre cada caixa; exibe dados; detalhes finais somente se valor_final não for NULL/]
    back([0 · Volta ao menu principal])
    invalidopt[Opção inválida]
    s --> choice
    choice -->|"1"| open
    choice -->|"2"| summary
    choice -->|"3"| move
    choice -->|"4"| close
    choice -->|"5"| history
    choice -->|"0"| back
    choice -->|"Outra"| invalidopt
    open -->|"SIM"| openerr
    open -->|"NÃO"| initial
    initial --> insert
    insert -->|"retorna ao submenu"| choice
    openerr --> choice
    summary -->|"NÃO"| sumerr
    summary -->|"SIM"| calc
    calc --> physical
    physical --> display
    display --> choice
    move -->|"NÃO"| moveerr
    move -->|"SIM"| movetype
    movetype --> value
    value -->|"<= 0"| invalid
    value -->|"Entrada ou > 0"| retire
    retire -->|"SIM"| invalid
    retire -->|"NÃO / Entrada"| reason
    invalid -->|"repete"| value
    reason --> choice
    close -->|"NÃO"| closeerr
    close -->|"SIM"| closecalc
    closecalc --> count
    count --> diff
    diff -->|"Sobra / falta / zero"| diffout
    diffout --> confirm
    confirm -->|"NÃO"| abort
    confirm -->|"SIM"| closeupd
    closeupd --> closeok
    closeok --> choice
    history --> has
    has -->|"NÃO"| none
    has -->|"SIM"| loop
    none --> choice
    loop --> choice
    invalidopt --> choice
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class s start;
    class choice decision;
    class open decision;
    class openerr error;
    class initial io;
    class insert db;
    class summary decision;
    class sumerr error;
    class calc process;
    class physical process;
    class display io;
    class move decision;
    class moveerr error;
    class movetype io;
    class value decision;
    class retire decision;
    class invalid error;
    class reason db;
    class close decision;
    class closeerr error;
    class closecalc process;
    class count io;
    class diff decision;
    class diffout io;
    class confirm decision;
    class abort error;
    class closeupd db;
    class closeok success;
    class history db;
    class has decision;
    class none io;
    class loop io;
    class back end;
    class invalidopt error;
```

## 06 · GERENCIAMENTO DE MESAS
```mermaid
flowchart TD
    s([Menu principal: mostrar_mesas() / ocupar / reservar / liberar])
    show[(mostrar_mesas(): SELECT número e status; exibe todas)]
    occupy[ocupar_mesa(): mostra mesas; lê número inteiro 1–10]
    ostatus{Status da mesa = Disponivel?}
    obusy[Mesa indisponível; encerra operação]
    oupdate[(UPDATE status='Ocupada')]
    ook[Confirma mesa ocupada]
    reserve[reservar_mesa(): mostra mesas; lê número inteiro 1–10]
    rstatus{Status = Disponivel?}
    rbusy[Mesa indisponível; encerra operação]
    rupdate[(UPDATE status='Reservada')]
    rok[Confirma reserva]
    release[liberar_mesa(): lê número inteiro 1–10]
    lstatus{Mesa já está Disponivel?}
    already[Informa que já está disponível]
    active{Existe pedido na mesa com status fora de entregue/cancelado?}
    block[Informa pedido em andamento; finalizar ou cancelar antes]
    lupdate[(UPDATE status='Disponivel')]
    lok[Confirma liberação]
    e([Retorna ao menu principal])
    s -->|"consulta"| show
    show --> e
    s -->|"ocupar"| occupy
    occupy --> ostatus
    ostatus -->|"NÃO"| obusy
    ostatus -->|"SIM"| oupdate
    oupdate --> ook
    ook --> e
    obusy --> e
    s -->|"reservar"| reserve
    reserve --> rstatus
    rstatus -->|"NÃO"| rbusy
    rstatus -->|"SIM"| rupdate
    rupdate --> rok
    rok --> e
    rbusy --> e
    s -->|"liberar"| release
    release --> lstatus
    lstatus -->|"SIM"| already
    lstatus -->|"NÃO"| active
    active -->|"SIM"| block
    active -->|"NÃO"| lupdate
    lupdate --> lok
    lok --> e
    already --> e
    block --> e
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class s start;
    class show db;
    class occupy process;
    class ostatus decision;
    class obusy error;
    class oupdate db;
    class ook success;
    class reserve process;
    class rstatus decision;
    class rbusy error;
    class rupdate db;
    class rok success;
    class release process;
    class lstatus decision;
    class already error;
    class active decision;
    class block error;
    class lupdate db;
    class lok success;
    class e end;
```

## 07 · GERENCIAMENTO DE DELIVERY
```mermaid
flowchart TD
    s([13 · listar_entregas(): SELECT pedidos INNER JOIN entregas; exclui entregue/cancelado])
    empty{Existem entregas pendentes?}
    none[/Informa que não há entregas pendentes/]
    list[/Percorre e exibe pedido, cliente, endereço, status e pagamento; status pronto + saiu_entrega indica 'Saiu para entrega'/]
    update[14 · atualizar_entrega(): lista entregas; solicita número do pedido]
    valid{Pedido existe, tipo='entrega' e status não entregue/cancelado?}
    invalid[Entrega não encontrada; interrompe]
    status[Chama atualizar_status_pedido(pedido_id, delivery=True)]
    exists{Pedido existe?}
    closed{Status entregue/cancelado?}
    closederr[Informa pedido encerrado]
    step{Status aberto?}
    prep[aberto → em_preparo; em_preparo → pronto]
    depart{Se pronto e ainda não saiu: pergunta se entregador saiu?}
    no[Não: sem alteração]
    flag[(Sim: UPDATE saiu_entrega=1; status permanece pronto)]
    done[Se pronto fora do ramo de saída: status → entregue]
    unknown[Status não reconhecido]
    upd[(UPDATE status; se entregue e mesa associada, libera mesa)]
    ok[Exibe status atualizado]
    e([Retorna ao menu principal])
    s --> empty
    empty -->|"NÃO"| none
    empty -->|"SIM"| list
    none --> e
    list --> e
    s -->|"atualizar entrega"| update
    update --> valid
    valid -->|"NÃO"| invalid
    valid -->|"SIM"| status
    status --> exists
    exists -->|"NÃO"| closederr
    exists -->|"SIM"| closed
    closed -->|"SIM"| closederr
    closed -->|"NÃO"| step
    step -->|"SIM"| prep
    step -->|"NÃO"| depart
    prep --> upd
    depart -->|"NÃO"| no
    depart -->|"SIM"| flag
    flag --> e
    depart -->|"não é delivery / já saiu: condição de transição pronta"| done
    done --> upd
    step -->|"outro"| unknown
    upd --> ok
    ok --> e
    invalid --> e
    closederr --> e
    no --> e
    unknown --> e
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class s start;
    class empty decision;
    class none io;
    class list io;
    class update process;
    class valid decision;
    class invalid error;
    class status process;
    class exists decision;
    class closed decision;
    class closederr error;
    class step decision;
    class prep process;
    class depart decision;
    class no error;
    class flag db;
    class done process;
    class unknown error;
    class upd db;
    class ok success;
    class e end;
```

## 08 · CONSULTAS, CARDÁPIO E RELATÓRIOS
```mermaid
flowchart TD
    s([Menu principal: consultas e relatórios])
    catalog[8 · mostrar_cardapio(): percorre categorias pizza, sobremesa, bebida]
    products[(SELECT produtos por categoria; exibe ID, nome/tamanho e preço)]
    tables[(9 · mostrar_mesas(): SELECT número e status; exibe todas as mesas)]
    one[3 · consultar_pedido(): lê ID inteiro e chama mostrar_pedido(ID)]
    found{Pedido existe?}
    missing[Informa pedido não encontrado]
    detail[(SELECT itens e cortesias; exibe cliente, tipo/mesa ou delivery/endereço, status, pagamento)]
    status[Se delivery + status pronto: exibe 'Saiu para entrega' se saiu_entrega=1; senão 'Pronto']
    items{Há itens?}
    noitems[/Exibe nenhum produto adicionado/]
    loop[Percorre itens; calcula subtotal quantidade × preço; mostra taxa se >0 e cortesias grátis]
    total[calcular_total(): soma subtotais + taxa de entrega; exibe total e situação do pagamento]
    all[(4 · listar_pedidos(): SELECT pedidos em ordem ID desc)]
    any{Há pedidos?}
    none[/Informa nenhum pedido cadastrado/]
    list[/Percorre pedidos; ajusta rótulo delivery pronto/saiu; exibe cliente, tipo, status e pagamento/]
    report[(15 · relatorio_vendas(): consulta pedidos pagos e pendentes não cancelados)]
    calc[Agrega quantidade paga, faturamento total e totais por dinheiro/Pix/cartão]
    display[Exibe pedidos pagos, aguardando pagamento, faturamento e formas de pagamento]
    e([Retorna ao menu principal])
    s -->|"cardápio"| catalog
    catalog --> products
    products --> e
    s -->|"mesas"| tables
    tables --> e
    s -->|"consulta individual"| one
    one --> found
    found -->|"NÃO"| missing
    found -->|"SIM"| detail
    detail --> status
    status --> items
    items -->|"NÃO"| noitems
    items -->|"SIM"| loop
    noitems --> total
    loop --> total
    total --> e
    s -->|"listar"| all
    all --> any
    any -->|"NÃO"| none
    any -->|"SIM"| list
    none --> e
    list --> e
    s -->|"relatório"| report
    report --> calc
    calc --> display
    display --> e
    missing --> e
    classDef process fill:#DCEBFA,stroke:#3973A8,color:#17324D;
    classDef decision fill:#FFF0B3,stroke:#B58A00,color:#493900;
    classDef success fill:#D9F2DF,stroke:#39834B,color:#173D20;
    classDef error fill:#F8D7DA,stroke:#B33A45,color:#5A1720;
    classDef db fill:#E8DDF7,stroke:#7952A5,color:#34204D;
    classDef io fill:#E7F1FC,stroke:#3973A8,color:#17324D;
    classDef start fill:#D9DEE7,stroke:#667085,color:#202939;
    classDef end fill:#D9DEE7,stroke:#667085,color:#202939;
    class s start;
    class catalog process;
    class products db;
    class tables db;
    class one process;
    class found decision;
    class missing error;
    class detail db;
    class status process;
    class items decision;
    class noitems io;
    class loop process;
    class total process;
    class all db;
    class any decision;
    class none io;
    class list io;
    class report db;
    class calc process;
    class display success;
    class e end;
```
