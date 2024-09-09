from tkinter import *
from logica.operacoes.adicao import adicao
from logica.operacoes.subtracao import subtracao
from logica.operacoes.multiplicacao import multiplicacao
from logica.operacoes.divisao import divisao
from logica.operacoes.raiz import raiz
from logica.operacoes.potenciacao import potenciacao

''' VARIAVEIS '''
#Definindo cores
cinza_claro = '#d3d3d3'
operador = ''
n = ''
resultado = 0
n_anterior = ''
n_temporario = 0
operacao = ''

''' FUNÇÕES '''
def guardar(numero): # Guarda os numerais
  global n
  global n_anterior
  global resultado
  
  n = n + numero # Variavel 'n' concatena com um novo insert
  label_resultado['text'] = str(n_anterior) + operador + n
  print('def guardar','\n','n_anterior:',n_anterior,'n:',n,'resultado:',resultado)

def type_op(op_logico): # Aciona o operador logico e guarda o ultimo numero em uma variavel temporario
  global operador
  global n
  global n_anterior
  global n_temporario
  global resultado
  
  operador = op_logico # Variavel guarda o operador em 'string'
  
  n_temporario = n # Guarda a variavel 'n' temporariamente
  
  if operador == '.':
    n_anterior = str(n_temporario) + operador
    n = ''
    print('N_ANTERIOR', n_anterior)
  elif n_anterior != '':
    n_anterior = resultado
    n = '' # Redefine a variavel 'n'
  elif n_temporario != 0:
    n_anterior = str(n_anterior) + str(n) # Define o valor de 'n_anterior' com base no 'n'
    n = '' # Redefine a variavel 'n'
  else:
    label_resultado['text'] = n_anterior + operador + n
  print('def type_op','\n','n_anterior:',n_anterior,'n:',n,'resultado:',resultado)
  
def calculo(): # Mostra resultado no Label
  global operador
  global n
  global n_anterior
  global resultado
  
  if operador == '+':
    resultado = adicao(float(n_anterior),float(n))
  elif operador == '-':
    resultado = subtracao(float(n_anterior),float(n))
  elif operador == '*':
    resultado = multiplicacao(float(n_anterior),float(n))
  elif operador == '/':
    resultado = divisao(float(n_anterior),float(n))
  n_anterior = resultado
  label_resultado['text'] = f'{resultado}'
  print('def calculo','\n','n_anterior:',n_anterior,'n:',n,'resultado:',resultado)


''' CONFIGURAÇÕES DA TELA '''

janela = Tk()
janela.title('CALCULADORA') #Titulo
janela.geometry('250x350') #Tamanho da janela
janela.config(bg=cinza_claro) #Cor

janela.iconphoto(False, PhotoImage(file='logo.png')) # Icone da Janela
janela.resizable(width=False,height=False) # Redimensionavel 

tela_resultado = Frame(janela, highlightbackground='black', highlightthickness=1, bd=0, bg='white')

''' TEXTO '''
label_resultado = Label(tela_resultado, text='Texto' , font='Arial 14 bold', fg='black', bg='white') # Criando um Label
tela_resultado.place(x=10,y=15,width=230, height=45)
label_resultado.pack(side=RIGHT,padx=15)# Monstrar Label

label_creditos = Label(janela, text='By Euzébio' , font='Arial 8', fg='black', bg=cinza_claro)
label_creditos.place(x=0,y=330)

''' BOTÕES NUMERICOS '''
''' Y = 68 '''
botao_numero_1 = Button(janela, command=lambda:guardar('1'), width=5, height=0, text='1', font='Arial 12',relief='raised', fg='black', bg=cinza_claro)
botao_numero_1.place(x=10,y=68)

botao_numero_2 = Button(janela, command=lambda:guardar('2'), width=5, height=0, text='2', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_2.place(x=68,y=68)

botao_numero_3 = Button(janela, command=lambda:guardar('3'), width=5, height=0, text='3', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_3.place(x=126,y=68)

''' Y = 104 '''
botao_numero_4 = Button(janela, command=lambda:guardar('4'), width=5, height=0, text='4', font='Arial 12',relief='raised', fg='black', bg=cinza_claro)
botao_numero_4.place(x=10,y=104)

botao_numero_5 = Button(janela, command=lambda:guardar('5'), width=5, height=0, text='5', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_5.place(x=68,y=104)

botao_numero_6 = Button(janela, command=lambda:guardar('6'), width=5, height=0, text='6', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_6.place(x=126,y=104)

''' Y = 140 '''
botao_numero_7 = Button(janela, command=lambda:guardar('7'), width=5, height=0, text='7', font='Arial 12',relief='raised', fg='black', bg=cinza_claro)
botao_numero_7.place(x=10,y=140)

botao_numero_8 = Button(janela, command=lambda:guardar('8'), width=5, height=0, text='8', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_8.place(x=68,y=140)

botao_numero_9 = Button(janela, command=lambda:guardar('9'), width=5, height=0, text='9', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_9.place(x=126,y=140)

botao_numero_0 = Button(janela, command=lambda:guardar('0'), width=5, height=0, text='0', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_numero_0.place(x=68,y=176)

''' BOTÕES LOGICOS '''
botao_adicao = Button(janela, command=lambda:type_op('+'), width=5, height=0, text='+', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_adicao.place(x=185,y=68)

botao_subtracao = Button(janela, command=lambda:type_op('-'), width=5, height=0, text='-', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_subtracao.place(x=185,y=104)

botao_multiplicacao = Button(janela, command=lambda:type_op('*'), width=5, height=0, font='Arial 12', text='×', relief='raised', fg='black', bg=cinza_claro)
botao_multiplicacao.place(x=185,y=140)

botao_divisao = Button(janela, command=lambda:type_op('/'), width=5, height=0, font='Arial 12', text='÷', relief='raised', fg='black', bg=cinza_claro)
botao_divisao.place(x=185,y=176)

botao_virgula = Button(janela, command=lambda:type_op('.'), width=5, height=0, font='Arial 12', text=',', relief='raised', fg='black', bg=cinza_claro)
botao_virgula.place(x=10,y=176)

botao_sinal = Button(janela, command=lambda:type_op('-'), width=5, height=0, font='Arial 12', text='+/-', relief='raised', fg='black', bg=cinza_claro)
botao_sinal.place(x=126,y=176)

botao_calculo = Button(janela, command=calculo,width=5, height=0, font='Arial 12', text='=', relief='raised', fg='black', bg=cinza_claro)
botao_calculo.place(x=185,y=212)

''' MAIN '''
janela.mainloop()

