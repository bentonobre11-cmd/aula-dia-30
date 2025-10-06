class Saldo:
    desconto = 20  # Atributo de classe para o desconto

    def __init__(self, nome, saldo_atual):
        self.nome = nome
        self.saldo_atual = saldo_atual

    def resultado(self):
        saldo_final = self.saldo_atual - Saldo.desconto
        print(f"O saldo final de {self.nome} é: {saldo_final}")

# Execução:
# Crie ao menos um objeto da classe Saldo.
cliente1 = Saldo("João", 100)

# Mostre na tela o saldo final desse cliente utilizando o método criado.
cliente1.resultado()
