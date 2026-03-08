#Construa um programa que calcule: Quanto custa encher o tanque de um carro que tem 50 litros de capacidade, está com 20 litros de combustível atualmente e o custo do combustível é de 5,80/litro?

#Passo1 saber quantos litros vai até encher
Capacidade_total_do_tanque = 50
Quantos_litros_ja_tem_no_tanque = 20
Quantidade_que_falta_para_encher = Capacidade_total_do_tanque - Quantos_litros_ja_tem_no_tanque
print("Faltam", Quantidade_que_falta_para_encher, "Litros para encher o tanque")

#Passo2 multiplicar quanto vai pelo valor do Litro
valor_do_litro_de_gasolina = 5.80
valor_do_litro_de_diesel = 5.03
print("O valor do Litro de combustível gasolina é de",valor_do_litro_de_gasolina)
print("O valor do Litro de combustível diesel é de",valor_do_litro_de_diesel)

valor_para_encher_o_tanque_com_gasolina = valor_do_litro_de_gasolina * Quantidade_que_falta_para_encher
valor_para_encher_o_tanque_com_diesel = valor_do_litro_de_diesel * Quantidade_que_falta_para_encher

#Passo3 Exibir
print("O valor total para encher o tanque com gasolina é de:", valor_para_encher_o_tanque_com_gasolina, "Reais")
print("O valor total para encher o tanque com diesel é de:", valor_para_encher_o_tanque_com_diesel, "Reais")
#E se fossemos encher com diesel a 5,03 o litro?

