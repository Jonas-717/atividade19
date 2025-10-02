# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.

frutas = {'Maça': 1.50, 'Banana': 1.75, 'Morango': 3.0}
escolha = input("Digite o nome de uma fruta (maça, banana e morango): ")



if escolha == "maça":
    print(frutas['Maça'],"Reais")
if escolha == "banana":
    print(frutas['Banana'],"Reais")
if escolha == "morango":
    print(frutas['Morango'],"Reais")