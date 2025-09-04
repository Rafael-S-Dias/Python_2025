class VMDService:
    def __init__(self):
        pass 

    def vmd(self, produto, m1, m2, m3):
        try:
            vmd = ((int(m1) + int(m2) + int(m3)) / 3) / 25
            print(f"O VMD do produto {produto.nome} é: {vmd:.2f}")
            return {"vmd": vmd}
        except Exception as e:
            print(f"Erro ao verificar o VMD: {e}")
            return None
