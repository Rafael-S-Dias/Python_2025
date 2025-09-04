from services.vmd_services import VMDService
from services.produto_services import ProdutoService

class EminService:
    def __init__(self):
        self.vmd_service = VMDService()
        self.produto_service = ProdutoService()
    
    def emin(self, produto, m1, m2, m3):
        try:
            vmd_resultado = self.vmd_service.vmd(produto, m1, m2, m3)
            if not vmd_resultado:
                print("Erro: VMD não foi calculado corretamente.")
                return None
            
            vmd = vmd_resultado["vmd"]
            
            tr = int(input("Digite o TR (Tempo de Reposição): "))
            emin = tr * vmd
            print(f"O Emin do produto {produto.nome} é: {emin:.2f}")
            return {"emin": emin}
        except ValueError:
            print("Erro: Entrada inválida. Certifique-se de que o TR é um número inteiro.")
            return None
