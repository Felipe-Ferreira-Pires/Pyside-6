

from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout, QSpinBox, QComboBox, QRadioButton
import sys
from cadastro import TelaCadastro
from login import TelaLogin

app = QApplication(sys.argv)


window = QWidget()
window.setWindowTitle("Meu primeiro programa!")
window.resize(500,500)

curso_recomendado= "" 

label = QLabel("Olá leitor do texto")
label.setStyleSheet("font-size:15px;")
label.setText("Olá novo leitor do texto")
# label.move(50,50)


nome = QLineEdit()
# nome.move(50,100)
#nome.resize(100,100)
nome.setPlaceholderText("Digite seu nome !")


text_idade = QLabel("Sua Idade")
idade = QSpinBox()
idade.setRange(1,120)
idade.setValue(18)


texto_area = QLabel ("Area de interesse: ")
area = QComboBox ()
area.addItem("Jogos")
area.addItem("Desenvolvimento Web")
area.addItem("Aplicativos")
area.addItem("Inteligencia Artificial")

texto_formato = QLabel("Formato do curso:")

individual  = QRadioButton("Individual")
grupo = QRadioButton("Em grupo")
tanto_faz  = QRadioButton("Tanto faz")

tanto_faz.setChecked(True)


button = QPushButton("Entrar")
# button.move(50,123)


botao_limpar = QPushButton("Limpar")
# botao_limpar.move(120,123)

botao_cadastrar= QPushButton("Cadastrar")
botao_retornar= QPushButton("Retornar")

botao_cadastrar.hide()
botao_retornar.hide()

mensagem = QLabel ("")
# mensagem.move(50,140)


def mostrar_mensagem():
   
    nome_dig = nome.text().strip()
    area_escolhida = area.currentText()
    idade_digitada = idade.value()
    global curso_recomendado

    if nome_dig == "":
        mensagem.setText("Digite seu nome!")
        return


    if area_escolhida == "Jogos":


        if idade_digitada < 8:
            curso = "Jogos educativos e lógica básica"


        elif idade_digitada < 12:
            curso = "Scratch - Criação de Jogos"


        elif idade_digitada < 14:
            curso = "Python básico para jogos"


        elif idade_digitada < 16:
            curso = "Python intermediário para jogos"


        elif idade_digitada < 18:
            curso = "Desenvolvimento de jogos com Python"


        elif idade_digitada < 25:
            curso = "Desenvolvimento de jogos avançado"


        elif idade_digitada < 40:
            curso = "Desenvolvimento profissional de jogos"


        elif idade_digitada < 60:
            curso = "Desenvolvimento de jogos e projetos pessoais"


        else:
            curso = "Desenvolvimento de jogos para todas as idades"


    # --- DESENVOLVIMENTO WEB ---
    elif area_escolhida == "Desenvolvimento Web":
        if idade_digitada < 12:
            curso = "Criação de Sites Simples e Lógica Web"
        elif idade_digitada < 16:
            curso = "HTML, CSS e JavaScript para Iniciantes"
        elif idade_digitada < 25:
            curso = "Desenvolvimento Web Full Stack (React, Node.js)"
        elif idade_digitada < 40:
            curso = "Arquitetura Web e Frameworks Modernos"
        else:
            curso = "Criação de Páginas Web e Blogs Pessoais"


    # --- APLICATIVOS ---
    elif area_escolhida == "Aplicativos":
        if idade_digitada < 12:
            curso = "Introdução à Lógica com App Inventor"
        elif idade_digitada < 16:
            curso = "Criação de Apps com App Inventor e Flutter Básico"
        elif idade_digitada < 25:
            curso = "Desenvolvimento Mobile (Flutter / React Native)"
        elif idade_digitada < 40:
            curso = "Desenvolvimento iOS (Swift) e Android (Kotlin)"
        else:
            curso = "Criação de Aplicativos Úteis para o Dia a Dia"


    # --- INTELIGÊNCIA ARTIFICIAL ---
    elif area_escolhida == "Inteligencia Artificial":
        if idade_digitada < 12:
            curso = "Conceitos Básicos e Uso Consciente de IA"
        elif idade_digitada < 16:
            curso = "Introdução ao Python e Chatbots"
        elif idade_digitada < 25:
            curso = "Machine Learning e Ciência de Dados com Python"
        elif idade_digitada < 40:
            curso = "Deep Learning, Redes Neurais e IA Generativa"
        else:
            curso = "Ferramentas de IA para Produtividade e Projetos"


    else:
        curso = "Nenhum curso definido para essa área"

    curso_recomendado= curso

    if individual.isChecked():
        formato = "Individual"
    elif grupo.isChecked():
        formato = "Em grupo"
    else:
        formato = "Tanto faz"



    mensagem.setText(
            "Olá, " +nome_dig +
            "!\nVocê tem: " + str(idade_digitada) +
            "\nÁrea escolhida: " +area_escolhida +
            "\nCurso recomendado: " +curso_recomendado+
            "\nFormato: "+formato 
    )

    botao_cadastrar.show()
    botao_retornar.show()
    botao_limpar.hide()
    button.hide()

def limpar():
     
    nome.clear()


    mensagem.clear()


    idade.setValue(18)

    tanto_faz.setChecked(True)


def retornar():
    nome.clear()


    mensagem.clear()


    idade.setValue(18)

    tanto_faz.setChecked(True)

    botao_retornar.hide()
    botao_cadastrar.hide()
    botao_limpar.show()
    button.show()


def abrir_cadastro():
    global janela_cadastro

    nome_dig = nome.text()
    idade_digitada = idade.value()
    area_escolhida =  area.currentText()

    
    if individual.isChecked():
        formato = "Individual"
    elif grupo.isChecked():
        formato = "Em grupo"
    else:
        formato = "Tanto faz"

    janela_cadastro = TelaCadastro(
        nome_dig,
        idade_digitada,
        area_escolhida,
        curso_recomendado,
        formato

    )
    janela_cadastro.show()

botao_cadastrar.clicked.connect(abrir_cadastro)
button.clicked.connect(mostrar_mensagem)
botao_retornar.clicked.connect(retornar)


botao_limpar.clicked.connect(limpar)

def abrir_login():
    global janela_login

    janela_login = TelaLogin()
    janela_login.show()

botao_login = QPushButton("Já tenho cadastro")
botao_login.clicked.connect(abrir_login)


# ==========================================
# ORGANIZAÇÃO DA TELA
# ==========================================

layout = QVBoxLayout()
layout.setContentsMargins(30, 25, 30, 25)
layout.setSpacing(12)

# Título
layout.addWidget(label)

# Nome
layout.addWidget(nome)

# Informações pessoais lado a lado
layoutIdade = QHBoxLayout()
layoutIdade.addWidget(text_idade)
layoutIdade.addWidget(idade)
layoutIdade.addStretch()

layout.addLayout(layoutIdade)

# Área de interesse
layout.addWidget(texto_area)
layout.addWidget(area)

# Formato do curso
layout.addWidget(texto_formato)

layoutFormato = QHBoxLayout()
layoutFormato.addWidget(individual)
layoutFormato.addWidget(grupo)
layoutFormato.addWidget(tanto_faz)

layout.addLayout(layoutFormato)

# Botões principais
layoutButton = QHBoxLayout()
layoutButton.addWidget(button)
layoutButton.addWidget(botao_limpar)

layout.addLayout(layoutButton)

# Resultado
layout.addWidget(mensagem)

# Cadastro e retorno
layout_cadastro = QHBoxLayout()
layout_cadastro.addWidget(botao_cadastrar)
layout_cadastro.addWidget(botao_retornar)

layout.addLayout(layout_cadastro)

# Login
layout.addWidget(botao_login)

window.setLayout(layout)

window.show()



app.exec()

