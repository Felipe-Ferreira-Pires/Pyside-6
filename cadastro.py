from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout, QSpinBox, QComboBox, QRadioButton
from banco import criar_banco, salvar_cadastro

class TelaCadastro(QWidget):
    def __init__ (self, nome, idade, area, curso, formato ):
        super().__init__()


        self.setWindowTitle("Cadastro")
        self.resize(400,400)

        self.nome=nome
        self.idade=idade
        self.area=area
        self.curso=curso
        self.formato=formato

        criar_banco()

        titulo = QLabel("Complete seu Cadastro")




       # self.nome = QLineEdit()
        #self.nome.setPlaceholderText("Digite seu nome")


        self.sobrenome = QLineEdit()
        self.sobrenome.setPlaceholderText("Digite seu sobrenome")


        dados = QLabel (
            "Nome: " +nome+
            "\nIdade: " +str(idade)+
            "\nArea Escolhida: " +area+
            "\nCurso Escolhido: "+curso+
            "\nFormato Escolhido: "+formato
        )
       
        self.contato = QLineEdit()
        self.contato.setInputMask("(99) 99999-9999;_")
        self.email = QLineEdit()
        self.email.setPlaceholderText("Digite seu e-mail")


        botao_confirmar_contato = QPushButton ("Confirmar Cadastro")
        botao_confirmar_contato.clicked.connect(self.confirmar_cadastro)


        self.senha = QLineEdit()
        self.senha.setPlaceholderText("Digite sua senha")
        self.senha.setEchoMode(QLineEdit.EchoMode.Password)


        self.confirmar_senha = QLineEdit()
        self.confirmar_senha.setPlaceholderText("Confirme sua senha")
        self.confirmar_senha.setEchoMode(QLineEdit.EchoMode.Password)


        self.mensagem = QLabel("")


        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(12)

        # Título
        layout.addWidget(titulo)

        # Resumo dos dados
        layout.addWidget(dados)

        # Informações complementares
        layout.addWidget(self.sobrenome)
        layout.addWidget(self.contato)
        layout.addWidget(self.email)

        # Senha
        layout.addWidget(self.senha)
        layout.addWidget(self.confirmar_senha)

        # Confirmar cadastro
        layout.addWidget(botao_confirmar_contato)

        # Mensagem de retorno
        layout.addWidget(self.mensagem)

        self.setLayout(layout)

    def confirmar_cadastro(self):


        email = self.email.text().strip()
        senha = self.senha.text()
        confirmar_senha = self.confirmar_senha.text()






        if not self.contato.hasAcceptableInput():
            self.mensagem.setText("Telefone preenchido de forma errada!")
            self.mensagem.setStyleSheet("color: red;")
                       
        elif "@" not in email or "." not in email.split("@")[-1]:


            self.mensagem.setText("Email preenchido Invalido")
            self.mensagem.setStyleSheet("color: red;")
           
        elif senha != confirmar_senha:
            self.mensagem.setText("As senhas nao sao iguais!")
            self.mensagem.setStyleSheet("color: red;")


        elif not senha:
            self.mensagem.setText("Digite uma senha!")
            self.mensagem.setStyleSheet("color: red;")
           
        else:
            try:
                nome_completo = self.nome+" "+self.sobrenome.text().strip()
                salvar_cadastro(
                    nome_completo,
                    self.idade,
                    self.area,
                    self.curso,
                    self.formato,
                    self.email.text(),
                    self.contato.text(),
                    self.senha.text()
                )


                self.mensagem.setText("Cadastro realizado com sucesso!")
                self.mensagem.setStyleSheet("color: green;")

            except Exception as erro:
                self.mensagem.setText("Erro ao salvar cadastro!")
                self.mensagem.setStyleSheet("color: red;")
                print(erro)






# fazer uma senha oculta & um if pra tentar verificar
# fazer o sobrenome
