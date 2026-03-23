# Solicita os dados ao usuário
nome_aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência do aparelho (em watts): "))
horas_dia = float(input("Digite o tempo médio de uso diário (em horas): "))

# Calcula o consumo mensal
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Exibe o resultado
print(f"\nAparelho: {nome_aparelho}")
print(f"Consumo mensal: {consumo_mensal:.2f} kWh")