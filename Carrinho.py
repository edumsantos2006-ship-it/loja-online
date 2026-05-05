class Carrinho:
    def __init__(self):
        self.itens = []

    
    def adicionar_produtos(self, produtos):
        self.itens.append(produtos)
        print(f" 🛒 {produtos.nome} foi adionado ao carrinho")

    def remover_produto(self, nome_do_produto):
      for i, item in enumerate(self.itens):
          if item.nome == nome_do_produto:
              del self.itens[i]
              print("removido")
              return
          else:
              print("nao encontrado")
    
    def exibir_resumo(self):
        print("\n--- RESUMO DO CARRINHO ---")
        total = 0

        for item in self.itens:
            item.exibir_detalhes()
            total += item.get_preco()
    
        print(f"TOTAL A PAGAR: R$ {total}")
        print("-"*45)