import sqlite3
import tkinter as tk
from tkinter import messagebox, simpledialog
ts = simpledialog
import sys
import os
import time
import requests

os.system("clear") #da aquela limpada no terminal ao iniciar o programa
#parte do banco de dados:
banco_login = sqlite3.connect("login.db")
banco_db = sqlite3.connect("dados.db")
cursor = banco_login.cursor()
cursor = banco_db.cursor()
banco_login.execute("CREATE TABLE IF NOT EXISTS login (id INTEGER PRIMARY KEY AUTOINCREMENT, usuario string, sobrenome string, senha string, email string)")

tela =  tk.Tk()

class logindb:
    def __init__(self):
        self.usuario = ""
        self.sobrenome = ""
        self.senha = ""
        self.email = ""
    def criar_login(self):
        while True: # nao sou muito bom com while entao vai so o true.
            print(" aqui pode ser adicionado numero e letra ")
            self.usuario = input("digite seu Nome: ").strip().lower()
            self.sobrenome = input("digite seu sobrenome: ").strip().lower()
            self.senha = input("digite sua senha: ").strip()
            self.email = input("digite seu email: ").strip().lower()

            if self.usuario == "" or self.sobrenome == "" or self.senha == "" or self.email == "":
                print("Preencha todos os campos!")
            else:
                #self.id = sum(ord(letra) for letra in self.email) MUDEI ACHEI ALGO MELHOR EXCLUIR DEPOIS
                banco_login.execute("CREATE TABLE IF NOT EXISTS login (id INTEGER PRIMARY KEY AUTOINCREMENT, usuario string, sobrenome string, senha string, email string)")
                banco_login.execute("""INSERT INTO login (usuario, sobrenome, senha, email) VALUES (?, ?, ?, ?)
                                    """, (self.usuario, self.sobrenome, self.senha, self.email))
                print("Cadastro realizado com sucesso!")
                banco_login.commit()
                break
    def consul_db():
        pass

class dados_db:
    def __init__(self): # inf de contrato e aditivos
        self.numero_do_ct = int
        self.data_do_ct = ""
        self.data_inicio = ""
        self.data_fim = ""
        self.valo_total = float
        self.tipo_de_process = ""
        self.numero_do_proce = int
        self.decricao_ct = ""
        self.empresa = ""
        self.pa = int
        self.data_ano_ct = int

        self.tem_adt = ""

        self.numero_do_adt = int
        self.data_do_aditivo = int
        self.tipo_de_adtivo = ""
        self.decricao_adt = ""
        self.ano_doadt = int

        self.id = 0 
    def cadastro_de_db(self):
        while True:
            print("cuidado onde pedir numero adicionar apenas numero caso nao ira reiniciar e voltar ao contrato: ")
            try:
                self.numero_do_ct = int(input("Numero do contrato: "))
                self.data_do_ct = input("Data do contrato: ").strip()
                self.data_inicio = input("Data de inicio do contrato: ").strip()
                self.data_fim = input("Data de fim do contrato: ").strip()
                self.valo_total = float(input("Valor do contrato: "))
                self.tipo_de_process = input("Tipo de processo: ").strip()
                self.numero_do_processo = int(input("numero do processo: "))
                self.decricao_ct = input("Decriçao: " ).strip()
                self.empresa = input("Empresa contratada: ").strip()
                self.pa = int(input("Numero do processo adm: "))
                self.data_ano_ct = int(input("ano da contratação: "))
                
                self.tem_adt = input("Tem aditivo \n digite s para adicionar ou n para sair = s/n: ").lower().strip()

                if self.tem_adt == "s":
                    self.numero_do_adt = int(input("Numero do aditivo: "))
                    self.data_do_aditivo = int(input("data do aditivo: "))
                    self.tipo_de_adtivo = input("Tipo de aditivo: ").strip()
                    self.decricao_adt = input("decriçao do aditivo: ").strip()
                    self.ano_doadt = int(input("ano do aditivo: "))
                    banco_db.execute("""CREATE TABLE IF NOT EXISTS aditivos (
                        numero_do_ct INTEGER NOT NULL PRIMARY KEY,
                        numero_do_adt INTEGER,
                        data_do_aditivo TEXT,
                        tipo_de_adtivo TEXT,
                        descricao_adt TEXT,
                        ano_doadt INTEGER,
                        FOREIGN KEY (numero_do_ct) REFERENCES contratos(numero_do_ct)
                    )""")
                    banco_db.execute("""INSERT INTO aditivos
                        (numero_do_ct, numero_do_adt, data_do_aditivo,
                        tipo_de_adtivo, descricao_adt, ano_doadt)
                        VALUES (?,?,?,?,?,?)""",
                        (self.numero_do_ct, self.numero_do_adt, self.data_do_aditivo,
                        self.tipo_de_adtivo, self.decricao_adt, self.ano_doadt))
                else:
                    print("sem aditivos adeus: ")
                    break

            except ValueError:
                print("Erro de valor so aceita numeros: valueerror")
                continue
            try:
                if self.numero_do_ct == '' or self.numero_do_proce == '' or self.decricao_ct == ''  or self.empresa == '' or self.decricao_ct == '':
                    print("return: erro vc precisa adicionar processos \n")

                else:
                    banco_db.execute("""CREATE TABLE IF NOT EXISTS contratos (
                        numero_do_ct INTEGER NOT NULL PRIMARY KEY,
                        data_do_ct TEXT,
                        data_inicio TEXT,
                        data_fim TEXT,
                        valo_total REAL,
                        tipo_de_process TEXT,
                        numero_do_processo INTEGER,
                        descricao_ct TEXT,
                        empresa TEXT,
                        pa INTEGER,
                        data_ano_ct INTEGER,
                        tem_adt TEXT
                    )""")
                    banco_db.execute("""INSERT INTO contratos
                        (numero_do_ct, data_do_ct, data_inicio, data_fim, valo_total,
                        tipo_de_process, numero_do_processo, descricao_ct, empresa,
                        pa, data_ano_ct, tem_adt)
                        VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                        (self.numero_do_ct, self.data_do_ct, self.data_inicio, self.data_fim,
                        self.valo_total, self.tipo_de_process, self.numero_do_processo,
                        self.decricao_ct, self.empresa, self.pa, self.data_ano_ct,
                        self.tem_adt))
                    




                banco_db.commit()
                ds = input("saindo de um tab ou enter ").lower()
                if ds == True:
                        print("adicionar outro iten..")
                        break

            except sqlite3.ProgrammingError:
                print("sem aditivo ")
                break


logado = input("Caso tenha conta para logar digite S,\n   caso nao tenha conta digite N para se cadrastrar\n").lower()
if logado == "s":
    entra = dados_db()
    entra.cadastro_de_db()
else:
    print("cadastro\n")
    user = logindb()
    user.criar_login()

tela.mainloop()