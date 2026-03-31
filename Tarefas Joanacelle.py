# A) Multiplicação de dois números

numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))   

resultado = numero1 * numero2
print("A multiplicação dos dois números é:", resultado)

# B) Média aritmética 

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))
num4 = float(input("Digite o quarto número: "))
num5 = float(input("Digite o quinto número: "))

media = (num1 + num2 + num3 + num4 + num5) / 5
print("A média dos cinco números é:", media)

# C) Imposto

valor_produto = float(input("Digite o valor do produto: "))
imposto = valor_produto * 0.08
valor_final = valor_produto + imposto
print("O valor final do produto com imposto é:", valor_final)

# D) Calculadora de subtracao

numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))   

resultado = numero1 - numero2
print("A subtração dos dois números é:", resultado)

# E) Calculadora de IMC

numero_altura = float(input("Digite a altura da pessoa em metros: "))
peso_pessoa = float(input("Digite o peso da pessoa em kg: "))
imc = peso_pessoa / (numero_altura ** 2)
print("O Índice de Massa Corporal (IMC) da pessoa é:", imc)

# F) Conversao de Celsius para Fahrenheit

celsius = float(input("Digite a temperatura em Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("A temperatura em Fahrenheit é:", fahrenheit)

# G) Calculadora de hora trabalhada

horas_trabalhadas = float(input("Digite o número de horas trabalhadas: "))
valor_hora = float(input("Digite o valor da hora de trabalho: "))
salario = horas_trabalhadas * valor_hora
print("O salário do funcionário é:", salario)
