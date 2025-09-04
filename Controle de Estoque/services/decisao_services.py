from services.produto_services import ProdutoService
from services.emin_services import EminService

class DecisaoService:
    def __init__(self):
        self.emin_service = EminService()
    
    def decisao(self, produto, m1, m2, m3):
        try:
            emin_resultado = self.emin_service.emin(produto, m1, m2, m3)
            if not emin_resultado:
                print("Erro: Não foi possível calcular o Emin.")
                return None

            emin = emin_resultado["emin"]
            
            ea = int(input("Digite o estoque atual: "))
            if ea > emin:
                print("Ação recomendada: NÃO COMPRAR.")
            else:
                print("Ação recomendada: COMPRAR.")
        except ValueError:
            print("Erro: Entrada inválida. Certifique-se de que o estoque atual é um número inteiro.")
            return None

