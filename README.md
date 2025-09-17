# ChatBot

Este projeto é um **chatbot simples** desenvolvido como exercício prático de **Machine Learning aplicado**.  
O objetivo principal foi criar um modelo de **classificação de intenções** a partir de um dataset artificial e integrá-lo em uma aplicação **Flask**.

---

## 📌 Etapas do Projeto

1. **Criação do Dataset**
   - Um conjunto de dados artificial foi criado utilizando **LLMs** (Large Language Models).
   - As intenções incluídas foram:
     - `saudação`
     - `despedida`
     - `pedido`
     - `sac` (suporte ao cliente).

2. **Tratamento dos Dados**
   - Limpeza e pré-processamento textual.
   - Vetorização para transformar texto em features numéricas.

3. **Treinamento do Modelo**
   - Implementação de um classificador usando **Regressão Logística**.
   - Avaliação do modelo, que apresentou boa performance nos testes offline.

4. **Integração com Flask**
   - O modelo foi carregado em uma aplicação Flask.
   - A API recebe a frase do usuário e retorna a **intenção prevista**.

---

## 🚀 Como Executar o Projeto

### 1. Clone o repositório

git clone https://github.com/victor-kakiuti-dev/ChatBot/

cd repositório


### 2. Crie o ambiente virtual e instale as dependências

python -m venv venv

source venv/bin/activate  # Linux/Mac

venv\Scripts\activate     # Windows

pip install -r requirements.txt


### 3.Rode a aplicação
python main.py


## Resultados

O modelo de regressão logística apresentou boa performance nos testes locais.

No entanto, ainda existem dificuldades na predição dentro do ambiente Flask, indicando que ajustes no pipeline de pré-processamento ou serialização do modelo podem ser necessários.
