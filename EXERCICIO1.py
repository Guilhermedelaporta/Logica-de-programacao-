#exercício 1: construa um programa que calcule quanto devemos cobrar em um projeto de programação se trabalhamos 8h por dia, demoramos 15 dias para fazer o projeto e cobramos 100/h?

#passo 1: saber o valor do dia
quantidade_de_horas_trabalhada_por_dia = 8
valor_cobrado_por_hora_trabalhada = 100
valor_por_dia = quantidade_de_horas_trabalhada_por_dia * valor_cobrado_por_hora_trabalhada
print("O valor cobrado por dia é de: ",valor_por_dia,"$")

#passo 2: multiplicar por quantos dias até acabar o projeto
dias_para_conclusao_do_projeto = 15
print("A data prevista para conclusão do projeto é de:", dias_para_conclusao_do_projeto,"dias")
valor_final_do_projeto = valor_por_dia * dias_para_conclusao_do_projeto

#passo 3: exibir
print("O valor total do projeto é de:",valor_final_do_projeto, "$")
