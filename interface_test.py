from tkinter import *

#Definindo cores
cinza_claro = '#d3d3d3'

janela = Tk()
janela.title('CALCULADORA') #Titulo
janela.geometry('200x250') #Tamanho da janela
janela.config(bg=cinza_claro) #Cor

janela.iconphoto(False, PhotoImage(file='logo.png')) # Icone da Janela
janela.resizable(width=False,height=False) # Redimensionavel 


label_nome = Label(janela, width=10, height=2, text="Nome" , font='Arial 14 bold', fg='red', bg=cinza_claro) # Criando um Label
label_nome.place(x=5,y=2)# Monstrar Label

botao_nome = Button(janela, width=5, text='1', relief='raised', fg='black', bg=cinza_claro)
botao_nome.place(x=10,y=50)

botao_nome = Button(janela, width=5, text='2', relief='raised', fg='black', bg=cinza_claro)
botao_nome.place(x=55,y=50)

botao_nome = Button(janela, width=5, text='3', relief='raised', fg='black', bg=cinza_claro)
botao_nome.place(x=100,y=50)

botao_nome = Button(janela, width=5, text='+', relief='raised', fg='black', bg=cinza_claro)
botao_nome.place(x=145,y=50)

janela.mainloop()