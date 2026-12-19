# MATHod

A MATHod é uma plataforma web educacional voltada para o
aprendizado da matemática por meio de métodos de estudo.

Nesta versão, foi desenvolvido o módulo de flashcards,
permitindo que o estudante organize conteúdos em baralhos
e revise seus conhecimentos matemáticos.

## Integrantes

- Aislanny Silva Fernandes
- Larícia Braga Lopes
- Thaís Gomes de Souza

## Documentação

[documentação do projeto (PDF)](docs/Documentacao_MATHod.pdf)

## Funcionalidades

- Cadastro e login de usuários.
- Cadastro e listagem de baralhos.
- Cadastro, listagem, edição e exclusão de flashcards.
- Filtragem de flashcards por baralho.
- Contagem de flashcards por baralho.
- Modo de estudo.
- Validação de dados.

## Tecnologias utilizadas

- Python
- Flask
- SQLAlchemy
- SQLite
- HTML
- CSS
- Jinja2

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/Laric000/Mathod.git
cd Mathod
```

### 2. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 3. Criar e popular o banco de dados

```bash
python seed.py
```

### 4. Executar a aplicação

```bash
python app.py
```

Acesse: http://127.0.0.1:5000

## Contas de demonstração

| Usuário | E-mail | Senha |
| --- | --- | --- |
| Ana | ana@example.com | Mathod123 |
| Pedro | pedro@example.com | Mathod123 |

## Estrutura do projeto

- controllers/: rotas e controladores.
- templates/: páginas HTML.
- static/: arquivos de estilização.
- app.py: inicialização da aplicação.
- models.py: modelos do banco de dados.
- funcoes.py: funções auxiliares e validações.
- seed.py: criação de dados fictícios.
- requirements.txt: dependências do projeto.

## Banco de dados

O sistema utiliza SQLite e possui três entidades:
Usuario, Baralho e Flashcard.

O banco de dados é criado automaticamente na pasta
instance durante a inicialização da aplicação.

## Trabalhos futuros

- Repetição espaçada.
- Acompanhamento do desempenho.
- Método Pomodoro.
- Resolução de questões.