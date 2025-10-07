import tkinter as tk
from tkinter import messagebox

class CalculadoraGUI:
    def __init__(self, master):
        self.master = master
        master.title("Calculadora GUI")

        self.numeros = []
        
        self.label = tk.Label(master, text="Insira um número:")
        self.label.pack()

        self.entrada = tk.Entry(master)
        self.entrada.pack()

        self.botao_adicionar = tk.Button(master, text="Adicionar Número", command=self.adicionar_numero)
        self.botao_adicionar.pack()

        self.botao_operacao = tk.Button(master, text="Selecionar Operação", command=self.selecionar_operacao)
        self.botao_operacao.pack()

        self.resultado_label = tk.Label(master, text="")
        self.resultado_label.pack()

    def adicionar_numero(self):
        try:
            numero = float(self.entrada.get())
            self.numeros.append(numero)
            self.entrada.delete(0, tk.END)
            self.resultado_label.config(text=f"Números atuais: {self.numeros}")
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira um número válido.")

    def selecionar_operacao(self):
        if not self.numeros:
            messagebox.showwarning("Aviso", "Nenhum número inserido ainda.")
            return
        
        janela_operacao = tk.Toplevel(self.master)
        janela_operacao.title("Escolha a Operação")

        tk.Button(janela_operacao, text="Soma (+)", command=lambda: self.calcular('+')).pack()
        tk.Button(janela_operacao, text="Subtração (-)", command=lambda: self.calcular('-')).pack()
        tk.Button(janela_operacao, text="Multiplicação (x)", command=lambda: self.calcular('*')).pack()
        tk.Button(janela_operacao, text="Divisão (/)", command=lambda: self.calcular('/')).pack()

    def calcular(self, operacao):
        if operacao == '+':
            resultado = sum(self.numeros)
        elif operacao == '-':
            resultado = self.numeros[0]
            for num in self.numeros[1:]:
                resultado -= num
        elif operacao == '*':
            resultado = 1
            for num in self.numeros:
                resultado *= num
        elif operacao == '/':
            resultado = self.numeros[0]
            try:
                for num in self.numeros[1:]:
                    resultado /= num
            except ZeroDivisionError:
                messagebox.showerror("Erro", "Divisão por zero.")
                return

        self.resultado_label.config(text=f"Resultado da operação '{operacao}': {resultado}")
        self.numeros = []  # resetar para nova operação

# Criar a janela principal
root = tk.Tk()
calculadora = CalculadoraGUI(root)
root.mainloop()

    

    
    
    
    
    
    
    
ft.app(target = main)