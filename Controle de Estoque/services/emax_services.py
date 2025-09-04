from services.emin_services import EminService

class EmaxService:
    def __init__(self):
        self.emin_service = EminService()
    
    def emax(self, produto, m1, m2, m3):
        try:
            emin_resultado = self.emin_service.emin(produto, m1, m2, m3)
            if not emin_resultado:
                print("Erro: Não foi possível calcular o Emin.")
                return None

            emin = emin_resultado["emin"]
            
            lr = int(input("Digite o LR (Lote de Reposição): "))
            emax = lr + emin
            print(f"O Emax do produto {produto.nome} é: {emax:.2f}")
            return {"emax": emax}
        except ValueError:
            print("Erro: Entrada inválida. Certifique-se de que o LR é um número inteiro.")
            return None
