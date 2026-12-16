from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout, QSpinBox, QComboBox, QRadioButton
import sqlite3
from banco import criar_banco, verificar_login 
from perfil import TelaPerfil


class TelaLogin(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")
        self.resize(400,400)

        criar_banco()

        titulo = QLabel("Ëntre na sua conta")

        self.email = QLineEdit()
        self.email.setPlaceholderText("Digite seu e-mail")

        self.senha = QLineEdit()
        self.senha.setPlaceholderText("Digite sua senha")

        self.senha.setEchoMode(QLineEdit.EchoMode.Password)

        self.botao_entrar = QPushButton("Entrar")
        self.botao_entrar.clicked.connect(self.fazer_login)

        self.senha.returnPressed.connect(self.fazer_login)

        self.mensagem = QLabel("")
        self.mensagem.setWordWrap(True)
        # Organização da tela
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(12)

        # Título
        layout.addWidget(titulo)

        # Dados de acesso
        layout.addWidget(self.email)
        layout.addWidget(self.senha)

        # Botão de entrada
        layout.addWidget(self.botao_entrar)

        # Mensagem de retorno
        layout.addWidget(self.mensagem)

        self.setLayout(layout)

    def fazer_login(self):
        email = self.email.text().strip()
        senha= self.senha.text()

        self.mensagem.clear()

        if not email or not senha:
            self.mensagem.setText(
                "Preencha o email e a senha!"
            )
            return

        usuario = verificar_login(email,senha)

        if usuario:
            self.perfil = TelaPerfil(usuario, self)
            self.perfil.show()
            self.hide()
        else: 
            self.mensagem.setText(
                "Email ou senha Incorretos"
            )
            self.mensagem.setStyleSheet("color:red; ")

        