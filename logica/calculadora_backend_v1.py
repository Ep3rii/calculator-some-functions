# Criar nova calculadora para ler um calculo e dar o resultado

from operacoes.adicao import adicao
from operacoes.subtracao import subtracao
from operacoes.multiplicacao import multiplicacao
from operacoes.divisao import divisao
from operacoes.potenciacao import potenciacao
from operacoes.raiz import raiz

# Variaveis
n1 = 0
n3 = 0
resultado = 0
historico = []
operacao1 = ""
operacao2 = ""

# Sistema
while(True):
    
    n3 = 0
    operacao1 = input("Deseja realizar o calculo ou ver o historico? ").upper()
    print()
    
    if operacao1 == "CALCULO":
        while(True):
            if n3 == 1:
                break
            
            elif n1 == 0:
                n1 = int(input("Insira o valor: ")) 
                operacao2 = input("Insira o operador: ")
                
                if operacao2 == "":  
                    while (True):
                        operacao2 = input("Insira o operador: ")
                        
                        if operacao2 != "":
                            break
                        
                elif operacao2 == "+":
                    n2 = int(input("Insira o valor: "))
                    resultado = adicao(n1,n2)
                    print(resultado)
                    historico.append([n1,operacao2,n2,"=",resultado])   
                                
                elif operacao2 == "-":
                    n2 = int(input("Insira o valor: "))
                    resultado = subtracao(n1,n2)
                    print(resultado)
                    historico.append([n1,operacao2,n2,"=",resultado])   
                                
                elif operacao2 == "*":
                    n2 = int(input("Insira o valor: "))
                    resultado = multiplicacao(n1,n2)
                    print(resultado)
                    historico.append([n1,operacao2,n2,"=",resultado])   
                                
                elif operacao2 == "/":
                    n2 = int(input("Insira o valor: "))
                    resultado = divisao(n1,n2)
                    print(resultado)
                    historico.append([n1,operacao2,n2,"=",resultado])
                    
                elif operacao2 == "**":
                    n2 = int(input("Insira o valor: "))
                    resultado = potenciacao(n1,n2)
                    print(resultado)
                    historico.append([n1,operacao2,n2,"=",resultado])
                    
                elif operacao2 == "//":
                    n2 = int(input("Insira o valor: "))
                    resultado = raiz(n1,n2)
                    print(resultado)
                    historico.append([n1,operacao2,n2,"=",resultado])
                    
                elif operacao2 == "exit" or operacao2 == "sair":
                    n3 = 1
                    n1 = 0
                    resultado = 0
                    
            elif n1 != 0:
                operacao2 = input("Insira o operador: ")
                
                resultadoAnterior = resultado
                
                if operacao2 == "":  
                    while (True):
                        operacao2 = input("Insira o operador: ")
                        
                        if operacao2 != "":
                            break
                        
                elif operacao2 == "+":
                    n2 = int(input("Insira o valor: "))
                    resultado = adicao(resultado,n2)
                    print(resultado)
                    historico.append([resultadoAnterior,operacao2,n2,"=",resultado])   
                                
                elif operacao2 == "-":
                    n2 = int(input("Insira o valor: "))
                    resultado = subtracao(resultado,n2)
                    print(resultado)
                    historico.append([resultadoAnterior,operacao2,n2,"=",resultado])   
                                
                elif operacao2 == "*":
                    n2 = int(input("Insira o valor: "))
                    resultado = multiplicacao(resultado,n2)
                    print(resultado)
                    historico.append([resultadoAnterior,operacao2,n2,"=",resultado])   
                                
                elif operacao2 == "/":
                    n2 = int(input("Insira o valor: "))
                    resultado = divisao(resultado,n2)
                    print(resultado)
                    historico.append([resultadoAnterior,operacao2,n2,"=",resultado])
                    
                elif operacao2 == "**":
                    n2 = int(input("Insira o valor: "))
                    resultado = potenciacao(resultado,n2)
                    print(resultado)
                    historico.append([resultadoAnterior,operacao2,n2,"=",resultado])
                    
                elif operacao2 == "//":
                    n2 = int(input("Insira o valor: "))
                    resultado = raiz(resultado,n2)
                    print(resultado)
                    historico.append([resultadoAnterior,operacao2,n2,"=",resultado])
                    
                elif operacao2 == "exit" or operacao2 == "sair":
                    n3 = 1     
                    n1 = 0   
                    resultado = 0
            
    elif operacao1 == "HISTORICO":
        for conta in historico:
            conta = map(str, conta)
            print(" ".join(conta))
            
        print()
        
    elif operacao1 == "EXIT" and "SAIR":
        break