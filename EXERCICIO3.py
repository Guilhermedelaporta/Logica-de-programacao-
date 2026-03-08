#Construa um programa que calcule: qual deve ser o bônus de um funcionário? Se ele vendeu mais de 1.000 unidades, o bônus tem que ser de 250, caso contrário, o bônus tem que ser de 50$

#Passo1:Saber quanto o funcionário vendeu
funcionario1 = "Guilherme"
funcionario1_vendas = 78
#Passo2:Saber quanto é a meta
meta = 1000
print(f"O valor da meta mensal é de {meta} reais em vendas")

#Passo3:comparar quanto o funcionário bateu com a meta para saber se foi batida ou não
if funcionario1_vendas >= meta:
    comissao = 250
    print(f"O funcionário {funcionario1} bateu a meta mensal de $ {meta} reais em vendas e recebeu a comissao de {comissao} reais")
else:
    comissao = 50
    print(f"O funcionário {funcionario1} não bateu a meta mensal de $ {meta} reais em vendas e recebeu a comissao de {comissao} reais")

#Passo4: exibir o resultado

