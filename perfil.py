from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout, QSpinBox, QComboBox, QRadioButton
import sqlite3

class TelaPerfil (QWidget): 
    def __init__(self, usuario, tela_login):
        super().__init__()

        self.tela_login = tela_login

        nome, idade, area, curso, formato, email, contato = usuario

        self.setWindowTitle("Sua Conta")
        self.resize(400,400)

        titulo = QLabel(f"Bem vindo(a), {nome}!")

        dados = QLabel (
            f'Nome: {nome}\n'
            f'Idade: {idade}\n'
            f'Area: {area}\n'
            f'Email: {email}\n'
            f'Contato: {contato}\n'
        )

        curso_recomendado = QLabel(
            f"Curso recomendado: {curso}\n"
            f'Formato: {formato}\n'
            )

        botao_sair = QPushButton("Sair da sua Conta")
        botao_sair.clicked.connect(self.sair_conta)

        layout = QVBoxLayout()
        layout.addWidget(titulo)
        layout.addWidget(dados)
        layout.addWidget(curso_recomendado)
        layout.addWidget(botao_sair)

        self.setLayout(layout)

    def sair_conta(self):
        self.tela_login.email.clear()
        self.tela_login.senha.clear()
        self.tela_login.mensagem.clear()
        self.tela_login.show()
        self.close()

