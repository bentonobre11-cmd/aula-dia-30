class Compra:
    valor_conta = 100  # Atributo de classe: valor total da conta antes do abatimento

    def __init__(self, nome_cliente, valor_abatido):
        self.nome_cliente = nome_cliente
        self.valor_abatido = valor_abatido

    def valor_final(self):
        valor_restante = Compra.valor_conta - self.valor_abatido
        print(f"O valor restante da conta para {self.nome_cliente} é: {valor_restante}")

# Exemplo de execução:
cliente_compra = Compra("Maria", 30)
cliente_compra.valor_final()


