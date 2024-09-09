from tkinter import *
from logica.operacoes.adicao import adicao
from logica.operacoes.subtracao import subtracao
from logica.operacoes.multiplicacao import multiplicacao
from logica.operacoes.divisao import divisao

''' VARIAVEIS '''
#Definindo cores
cinza_claro = '#d3d3d3'

# Possiveis variaveis para uma calculadora
numero = []
primeiroNum = ''
segundoNum = ''
operador = ''
resultado = ''

''' FUNÇÕES '''
def guardar(entrada): 
  global numero
  global primeiroNum
  global segundoNum
  global operador
  global resultado
  
  numero.append(entrada)
  
  if operador == "":
    primeiroNum = ''.join(numero)
  else:
    segundoNum = ''.join(numero)
    
  label_resultado['text'] = str(primeiroNum) + str(operador) + str(segundoNum)
  print('def guardar','\n','primeiroNum:', primeiroNum, 'numero:', numero, 'resultado:', resultado)

def tipo_op(entrada):
  global numero
  global primeiroNum
  global segundoNum
  global operador
  global resultado
  
  if entrada == "+": 
    if operador == "+":
      numero = []
      pass
    else:
      operador = entrada
      numero = []
            
  elif entrada == "*":
    if operador == "*":
      numero = []
      pass
    else:
      operador = entrada
      numero = []
      
  elif entrada == "/":
    if operador == "/":
      numero = []
      pass
    else:
      operador = entrada
      numero = []
      
  elif entrada == "-":
    if operador == "-":
      numero = []
      pass
    else:
      operador = entrada
      numero = []
      
  elif entrada == ".":
    if primeiroNum == "":
      numero.append("0.")
      primeiroNum = ''.join(numero)
    elif primeiroNum != "" and segundoNum == "":
      numero.append(".")
      primeiroNum = ''.join(numero)
    elif operador != ".":
      if primeiroNum != "" and segundoNum == "":
        numero.append("0.")
        segundoNum = ''.join(numero)
      elif segundoNum != "":
        numero.append(".")
        segundoNum = ''.join(numero)
      
  elif entrada == "i":
    if primeiroNum[0] == "-":
      primeiroNum = primeiroNum.replace("-","")
    elif operador == "":
      primeiroNum = "-" + primeiroNum
    elif operador != "":
      if segundoNum[0] == "-":
        segundoNum = segundoNum.replace("-","")
      else:
        segundoNum = "-" + segundoNum
      
  elif entrada == "CE":
    numero = []
    if segundoNum == "":
      primeiroNum = ''.join(numero)
    else:
      segundoNum = ''.join(numero)
      
  elif entrada == "C":
    operador = ''
    numero = []
    primeiroNum = ''
    segundoNum = ''
    
  elif entrada == "E":
    numero.pop()
    if segundoNum == "":
      primeiroNum = ''.join(numero)
    else:
      segundoNum = ''.join(numero)
    
  if primeiroNum == "":
    label_resultado['text'] = "0"
  elif segundoNum == "":
    label_resultado['text'] = str(primeiroNum) + str(operador)
  elif segundoNum[0] == "-":
    label_resultado['text'] = str(primeiroNum) + str(operador) + '(' + str(segundoNum) + ')'
  else:
    label_resultado['text'] = str(primeiroNum) + str(operador) + str(segundoNum)
    
  print('def tipo_op','\n','primeiroNum:', primeiroNum, 'numero:', numero)

def calculo():
  global numero
  global primeiroNum
  global segundoNum
  global operador
  global resultado
  
  if operador != "":
    if operador == '+':
      resultado = adicao(float(primeiroNum), float(segundoNum))
    elif operador == '-':
      resultado = subtracao(float(primeiroNum), float(segundoNum))
    elif operador == '*':
      resultado = multiplicacao(float(primeiroNum), float(segundoNum))
    elif operador == '/':
      resultado = divisao(float(primeiroNum), float(segundoNum))

  segundoNum = ''
  numero = []
  primeiroNum = str(resultado)
  label_resultado['text'] = f'{resultado}'
  
  print('def calculo','\n','primeiroNum:', primeiroNum, 'segundoNum:', segundoNum, 'resultado:', resultado)

''' CONFIGURAÇÕES DA TELA '''
janela = Tk() # Criar Tela
janela.title('CALCULADORA') #Titulo
janela.geometry('250x350') #Tamanho da janela
janela.config(bg=cinza_claro) #Cor
# janela.iconphoto(False, PhotoImage(file='logo.png')) # Icone da Janela
janela.resizable(width=False,height=False) # Redimensionavel 

''' TEXTOS '''
tela_resultado = Frame(janela, highlightbackground='black', highlightthickness=1, bd=0, bg='white')# Definindo Tela Resultado
label_resultado = Label(tela_resultado, text='0' , font='Arial 14 bold', fg='black', bg='white') # Criando um Label
tela_resultado.place(x=10,y=15,width=230, height=45)# Posição do Label
label_resultado.pack(side=RIGHT,padx=15)# Monstrar Label

label_creditos = Label(janela, text='By Euzébio' , font='Arial 8', fg='black', bg=cinza_claro)# Creditos da Aplicação
label_creditos.place(x=0,y=330)# Posição

''' BOTÕES DA CALCULADORA '''
# Y = 68 
botao_numero_1 = Button(janela, command=lambda:guardar('1'), width=5, height=0, text='1', font='Arial 12',relief='raised', fg='black', bg=cinza_claro)
botao_numero_1.place(x=10,y=104)

botao_numero_2 = Button(janela, command=lambda:guardar('2'), width=5, height=0, text='2', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_2.place(x=68,y=104)

botao_numero_3 = Button(janela, command=lambda:guardar('3'), width=5, height=0, text='3', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_3.place(x=126,y=104)

# Y = 140 
botao_numero_4 = Button(janela, command=lambda:guardar('4'), width=5, height=0, text='4', font='Arial 12',relief='raised', fg='black', bg=cinza_claro)
botao_numero_4.place(x=10,y=140)

botao_numero_5 = Button(janela, command=lambda:guardar('5'), width=5, height=0, text='5', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_5.place(x=68,y=140)

botao_numero_6 = Button(janela, command=lambda:guardar('6'), width=5, height=0, text='6', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_6.place(x=126,y=140)

# Y = 176
botao_numero_7 = Button(janela, command=lambda:guardar('7'), width=5, height=0, text='7', font='Arial 12',relief='raised', fg='black', bg=cinza_claro)
botao_numero_7.place(x=10,y=176)

botao_numero_8 = Button(janela, command=lambda:guardar('8'), width=5, height=0, text='8', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_8.place(x=68,y=176)

botao_numero_9 = Button(janela, command=lambda:guardar('9'), width=5, height=0, text='9', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_9.place(x=126,y=176)

# Y = 212
botao_numero_0 = Button(janela, command=lambda:guardar('0'), width=5, height=0, text='0', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_0.place(x=68,y=212)

# BOTÕES LOGICOS
# # Y = 68 
botao_limpar = Button(janela, command=lambda:tipo_op('CE'), width=5, height=0, text='CE', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_limpar.place(x=10,y=68)

botao_limpartudo = Button(janela, command=lambda:tipo_op('C'), width=5, height=0, text='C', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_limpartudo.place(x=68,y=68)

botao_apagar = Button(janela, command=lambda:tipo_op('E'), width=5, height=0, text='E', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_apagar.place(x=126,y=68)

botao_divisao = Button(janela, command=lambda:tipo_op('/'), width=5, height=0, text='÷', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_divisao.place(x=185,y=68)

# Y = 140 
botao_multiplicacao = Button(janela, command=lambda:tipo_op('*'), width=5, height=0, text='×', font='Arial 12', relief='raised', fg='black', bg=cinza_claro) 
botao_multiplicacao.place(x=185,y=104)

botao_subtracao = Button(janela, command=lambda:tipo_op('-'), width=5, height=0, font='Arial 12', text='-', relief='raised', fg='black', bg=cinza_claro)
botao_subtracao.place(x=185,y=140)

# Y = 176
botao_somar = Button(janela, command=lambda:tipo_op('+'), width=5, height=0, font='Arial 12', text='+', relief='raised', fg='black', bg=cinza_claro)
botao_somar.place(x=185,y=176)

# Y = 212
botao_inverter = Button(janela, command=lambda:tipo_op('i'), width=5, height=0, font='Arial 12', text='+/-', relief='raised', fg='black', bg=cinza_claro)
botao_inverter.place(x=10,y=212)

botao_virgula = Button(janela, command=lambda:tipo_op('.'), width=5, height=0, font='Arial 12', text=',', relief='raised', fg='black', bg=cinza_claro)
botao_virgula.place(x=126,y=212)

botao_calculo = Button(janela, command=calculo,width=5, height=0, font='Arial 12', text='=', relief='raised', fg='black', bg=cinza_claro)
botao_calculo.place(x=185,y=212)

''' MAIN '''
janela.mainloop()