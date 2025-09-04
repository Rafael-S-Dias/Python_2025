from services.produto_services import ProdutoService
from services.vmd_services import VMDService
from services.emin_services import EminService
from services.emax_services import EmaxService
from services.decisao_services import DecisaoService
import os

def main():
    produto_service = ProdutoService()
    vmd_service = VMDService()
    emin_service = EminService()
    emax_service = EmaxService()
    decisao_service = DecisaoService()

    produto = None
    m1 = m2 = m3 = None  

    while True:
        os.system("cls || clear")
        print("Bem-vindo ao sistema de controle de estoque!")
        print("Escolha uma opção:")
        print("[1] Criar Produto")
        print("[2] Verificar VMD")
        print("[3] Verificar Estoque Mínimo (Emin)")
        print("[4] Verificar Estoque Máximo (Emax)")
        print("[5] Verificar Necessidade de Compra")
        print("[0] Sair")

        escolha = input("\nDigite o número da opção desejada: ")

        if escolha == "1":
            produto = produto_service.criar_produto()
        elif escolha == "2":
            if produto:
                m1 = input("Digite a quantidade de produtos vendidos no primeiro mês: ")
                m2 = input("Digite a quantidade de produtos vendidos no segundo mês: ")
                m3 = input("Digite a quantidade de produtos vendidos no terceiro mês: ")
                print("Vendas registradas com sucesso!")
            else:
                print("Você precisa criar um produto primeiro (opção 1).")
        elif escolha == "3":
            if produto and all([m1, m2, m3]):
                emin_service.emin(produto, m1, m2, m3)
            else:
                print("Você precisa criar um produto e registrar as vendas primeiro (opções 1 e 2).")
        elif escolha == "4":
            if produto and all([m1, m2, m3]):
                emax_service.emax(produto, m1, m2, m3)
            else:
                print("Você precisa criar um produto e registrar as vendas primeiro (opções 1 e 2).")
        elif escolha == "5":
            if produto and all([m1, m2, m3]):
                decisao_service.decisao(produto, m1, m2, m3)
            else:
                print("Você precisa criar um produto e registrar as vendas primeiro (opções 1 e 2).")
        elif escolha == "0":
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

        input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    main()
