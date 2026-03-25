import datetime


def calcular_montante(capital, taxa_juros, meses):
    return capital * (1 + (taxa_juros / 100)) ** meses

def simulador():

    tipo = input("Escolha o tipo de investimento (CDB ou LCI): ")

    try:
   
        capital = float(input("Digite o valor do capital: "))
        taxa = float(input("Digite a taxa de juros mensal (em %): "))
        meses = int(input("Digite o número de meses: "))

        input("Pressione Enter para calcular o montante...")

        resultado = calcular_montante(capital, taxa, meses)

        data_atual = datetime.date.today()
        
        dias_vencimento = meses * 30
        data_vencimento = data_atual + datetime.timedelta(days=dias_vencimento)

        print("\nResumo do investimento:")
        print(f"Tipo de investimento: {tipo.upper()}")
        print(f"Capital inicial: R$ {capital:.2f}")
        print(f"Taxa de juros: {taxa:.2f}%")
        print(f"Prazo: {meses} meses")
        print(f"Montante: R$ {resultado:.2f}")
        
        print("\nDatas:")
       
        print(f"Aplicação: {data_atual.strftime('%d/%m/%Y')}")
        print(f"Vencimento: {data_vencimento.strftime('%d/%m/%Y')}")

    except ValueError:
      
        print("\nEntrada inválida!")
        print("Insira valores numéricos para o capital, taxa de juros e meses.")
    
    input("\nPressione Enter para sair...") 

if __name__ == "__main__":
    simulador()