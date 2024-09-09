from tkinter import *
from logica.operacoes.adicao import adicao
from logica.operacoes.subtracao import subtracao
from logica.operacoes.multiplicacao import multiplicacao
from logica.operacoes.divisao import divisao
from logica.operacoes.invsinal import invsinal

''' VARIAVEIS '''
#Definindo cores
cinza_claro = '#d3d3d3'

#Operadores
operador = ''
operador_temp = ''

#Numeros
num = ''
num_ant = ''
num_temp_guard = 0
num_temp_op = 0

resultado = 0

''' FUNÇÕES '''
def guardar(numero): # Guarda os numerais
  global num
  global num_ant
  global resultado

  num = num + numero # Variavel 'n' concatena com um novo insert
  label_resultado['text'] = str(num_ant) + operador + num
  print('def guardar','\n','n_anterior:', num_ant, 'n:', num, 'resultado:', resultado)

def type_op(op_logico): # Aciona o operador logico e guarda o ultimo numero em uma variavel temporario
  global operador
  global operador_temp
  global num
  global num_ant
  global num_temp_guard
  global resultado

  if operador == '':
    operador = op_logico # Variavel guarda o operador em 'string'
    operador_temp = operador
    num_temp_guard = num # Guarda a variavel 'n' temporariamente

    # colcar as condiciomais
    label_resultado['text'] = num + operador

    if operador == '.':
      num_ant = str(num_temp_guard) + operador
      num = ''
      print('N_ANTERIOR', num_ant)
    elif num_ant != '':
      num_ant = resultado
      num = '' # Redefine a variavel 'n'
    elif num_temp_guard != 0:
      num_ant = str(num_ant) + str(num) # Define o valor de 'n_anterior' com base no 'n'
      num = '' # Redefine a variavel 'n'
    else:
      label_resultado['text'] = num_ant + operador + num
    print('def type_op','\n','n_anterior:', num_ant, 'n:', num, 'resultado:', resultado)
  else:
    calculo()
    
################################################## 
    
def calculo(): # Mostra resultado no Label
  global operador
  global num
  global num_ant
  global resultado
  global operador_temp

  if operador == '':
    operador = operador_temp
    if operador == '+':
      resultado = adicao(num_ant, num)
      operador = ''
    elif operador == '-':
      resultado = subtracao(float(num_ant), float(num))
      operador = ''
    elif operador == '*':
      resultado = multiplicacao(float(num_ant), float(num))
      operador = ''
    elif operador == '/':
      resultado = divisao(float(num_ant), float(num))
      operador = ''
  elif operador != '':
    if operador == '+':
      resultado = adicao(num_ant, num)
      operador = ''
    elif operador == '-':
      resultado = subtracao(float(num_ant), float(num))
      operador = ''
    elif operador == '*':
      resultado = multiplicacao(float(num_ant), float(num))
      operador = ''
    elif operador == '/':
      resultado = divisao(float(num_ant), float(num))
      operador = ''
  num_ant = resultado
  label_resultado['text'] = f'{resultado}'
  print('def calculo','\n','n_anterior:', num_ant, 'n:', num, 'resultado:', resultado)


''' CONFIGURAÇÕES DA TELA '''

janela = Tk()
janela.title('CALCULADORA') #Titulo
janela.geometry('250x350') #Tamanho da janela
janela.config(bg=cinza_claro) #Cor

janela.iconphoto(False, PhotoImage(file='logo.png')) # Icone da Janela
janela.resizable(width=False,height=False) # Redimensionavel 

tela_resultado = Frame(janela, highlightbackground='black', highlightthickness=1, bd=0, bg='white')

''' TEXTO '''
label_resultado = Label(tela_resultado, text='0' , font='Arial 14 bold', fg='black', bg='white') # Criando um Label
tela_resultado.place(x=10,y=15,width=230, height=45)
label_resultado.pack(side=RIGHT,padx=15)# Monstrar Label

label_creditos = Label(janela, text='By Euzébio' , font='Arial 8', fg='black', bg=cinza_claro)
label_creditos.place(x=0,y=330)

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
botao_limpar = Button(janela, command=lambda:type_op('CE'), width=5, height=0, text='CE', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_limpar.place(x=10,y=68)

botao_limpartudo = Button(janela, command=lambda:type_op('C'), width=5, height=0, text='C', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_limpartudo.place(x=68,y=68)

botao_apagar = Button(janela, command=lambda:type_op('E'), width=5, height=0, text='E', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_apagar.place(x=126,y=68)

botao_divisao = Button(janela, command=lambda:type_op('÷'), width=5, height=0, text='÷', font='Arial 12', relief='raised', fg='black', bg=cinza_claro)
botao_divisao.place(x=185,y=68)

botao_multiplicacao = Button(janela, command=lambda:type_op('×'), width=5, height=0, text='×', font='Arial 12', relief='raised', fg='black', bg=cinza_claro) 
botao_multiplicacao.place(x=185,y=104)

botao_subtracao = Button(janela, command=lambda:type_op('-'), width=5, height=0, font='Arial 12', text='-', relief='raised', fg='black', bg=cinza_claro)
botao_subtracao.place(x=185,y=140)

botao_somar = Button(janela, command=lambda:type_op('+'), width=5, height=0, font='Arial 12', text='+', relief='raised', fg='black', bg=cinza_claro)
botao_somar.place(x=185,y=176)

botao_inverter = Button(janela, command=lambda:type_op('i'), width=5, height=0, font='Arial 12', text='+/-', relief='raised', fg='black', bg=cinza_claro)
botao_inverter.place(x=10,y=212)

botao_virgula = Button(janela, command=lambda:type_op('.'), width=5, height=0, font='Arial 12', text=',', relief='raised', fg='black', bg=cinza_claro)
botao_virgula.place(x=126,y=212)

botao_calculo = Button(janela, command=calculo,width=5, height=0, font='Arial 12', text='=', relief='raised', fg='black', bg=cinza_claro)
botao_calculo.place(x=185,y=212)

''' MAIN '''
janela.mainloop()