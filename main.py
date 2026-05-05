from Roupa import Roupa
from Eletronico import Eletronico
from Carrinho import Carrinho


def exibir_menu():
    print("\n" + "="*45)
    print("🏪 MENU DA LOJA ONLINE 🏪".center(45))
    print("="*45)
    print("[ 1 ] 👕 Adicionar roupa")
    print("[ 2 ] ⚡ Adicionar eletronico")
    print("[ 3 ] 🛒 Ver resumo do carrinho")
    print("[ 4 ] Remover item do carrinho")
    print("[ 0 ] ❌ Sair ")
    print("="*45)

def main():

    carrinho = Carrinho()

    print("\n Bem-Vindo ao sistema de gestão de loja: ")

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\n ---- Cadastrando Roupa ----")
            nome = input("Nome da Roupa: ")
            

            try:
                preco = float(input("Preço: R$"))
                tamanho = input("Tamanho (P\M\G): ")
                nova_roupa = Roupa(nome, preco, tamanho )
                carrinho.adicionar_produtos(nova_roupa)
            except ValueError:
                print("⚠️ Erro: Por favor digite um valor de numero valido!!")

        elif opcao == "2":
            print("\n --- Cadastrando Eletroônico ---")
            nome = input("Nome do Eletrônico: ")
            try:
                preco = float(input("Preço: R$ "))
                voltagem = input("Voltagem (ex: 110v/220v): ")
                novo_eletronico = Eletronico(nome, preco, voltagem)
                carrinho.adicionar_produtos(novo_eletronico)
            except ValueError:
                print("⚠️ Erro: por favor, digite um valor de numero valido!!")

        elif opcao =="3":
            carrinho.exibir_resumo()
        
        elif opcao == "4":
            nome_do_produto = input("Nome do produto que deseja remover:")
            carrinho.remover_produto(nome_do_produto)

        elif opcao == "0":
            print(" Encerrando o sistema. Até logo!\n")
            break
        else:
            print("\n⚠️ Opção inavlida! por favor, escolha um número de 0 a 3")

if __name__ == "__main__":
    main()