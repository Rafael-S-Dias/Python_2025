from models.produto_models import Produto

class ProdutoService:
    def criar_produto(self):
        try:
            nome = input("Digite o nome do produto: ")
            preco = float(input("Digite o preço do produto: "))

            produto = Produto(nome, preco)
            print("Produto criado com sucesso!")
            return produto
        except ValueError:
            print("Erro: Entrada inválida.")
            return None
    