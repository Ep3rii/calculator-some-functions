from tkinter import *

janela = Tk()
janela.title('')
janela.geometry('300x450')
janela.config(bg='black')
janela.resizable(width=False,height=False)

global contador
contador = 0

def ttexto():
  global contador
  texto_1 = 'TEXTO 1'
  texto_2 = 'TEXTO 2'
  if contador == 0:
    label_teste['text'] = texto_1
    contador = 1
  else:
    label_teste['text'] = texto_2
    contador = 0

label_teste = Label(janela, text='', font='Arial 14 bold', width=15, fg='red')
label_teste.place(x=65,y=45)


botao_texto = Button(janela, text='Alterar o texto',font='Arial 14 bold' , command=ttexto, width=15, height=1)
botao_texto.place(x=65,y=200)

botao_sair = Button(janela, text='Sair',font='Arial 14 bold' , command=exit, width=5, height=1)
botao_sair.place(x=120,y=250)

mainloop()