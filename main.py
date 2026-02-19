from utilitarios import (
    cadastrar_categoria,
    cadastrar_transacao,
    saldo_total
)

# categorias
categoria_receitas = cadastrar_categoria("Receitas")
categoria_contas = cadastrar_categoria("Contas Fixas")
categoria_viagens = cadastrar_categoria("Viagens")
categoria_lazer = cadastrar_categoria("Lazer")

# transações
cadastrar_transacao(descricao="Salário jan/2025",valor=10000.0,categoria=categoria_receitas)
cadastrar_transacao(descricao="Mesada Laura jan/2025",valor=200.0,categoria=categoria_contas)
cadastrar_transacao(descricao="Ingresso Show",valor=-180.0,categoria=categoria_lazer)
cadastrar_transacao(descricao="Conta de Luz",valor=-180.0,categoria=categoria_contas)
cadastrar_transacao(descricao="Praia",valor=-350.0,categoria=categoria_viagens)

total = saldo_total()
print("saldo total : ", total)