# Python Backend + IA

> **Repositório de estudos práticos em desenvolvimento backend com foco em IA**  
> Stack: Python · FastAPI · OpenAI GPT-4 · LangChain · FAISS · SQLite

Este repositório contém três projetos práticos que exploram diferentes aspectos do desenvolvimento backend moderno com integração de IA: APIs REST, chatbots com LLMs e busca semântica com embeddings.

---

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação](#instalação)
- [Projeto 1: API REST com FastAPI](#projeto-1-api-rest-com-fastapi)
- [Projeto 2: Chatbot com LangChain](#projeto-2-chatbot-com-langchain)
- [Projeto 3: Busca Semântica com FAISS](#projeto-3-busca-semântica-com-faiss)
- [Testes](#testes)
- [Docker](#docker)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)

---

## 🎯 Visão Geral

### Projeto 1 - API de Biblioteca Virtual
API REST completa para gerenciar livros usando FastAPI e SQLite. Demonstra boas práticas de desenvolvimento de APIs, incluindo validação de dados, tratamento de erros, documentação automática e testes unitários.

### Projeto 2 - Chatbot Python Expert
Chatbot interativo usando LangChain e GPT-4 da OpenAI para responder perguntas sobre programação Python. Explora integração com LLMs, gerenciamento de memória de conversação e tratamento de contexto.

### Projeto 3 - Sistema de Busca Semântica
Sistema de busca semântica usando embeddings (sentence-transformers) e FAISS. Demonstra como implementar busca por similaridade vetorial, uma técnica fundamental em aplicações de IA modernas.

---

## 📁 Estrutura do Projeto

```
python-backend-ia-studies/
├── q1_library_api/              # Projeto 1 — FastAPI + SQLite
│   ├── app/
│   │   ├── main.py              # Aplicação FastAPI principal
│   │   ├── models.py            # Modelos SQLAlchemy
│   │   ├── schemas.py           # Schemas Pydantic
│   │   ├── database.py          # Configuração do banco
│   │   └── routers/
│   │       └── books.py         # Endpoints de livros
│   └── tests/
│       └── test_books.py        # Testes unitários
│
├── q2_chatbot/                  # Projeto 2 — LangChain + OpenAI
│   ├── chatbot.py               # Chatbot interativo
│   └── examples.py              # Exemplos de Q&A
│
├── q3_semantic_search/          # Projeto 3 — Embeddings + FAISS
│   ├── documents/
│   │   └── sample_docs.py       # Documentos de exemplo
│   ├── embeddings.py            # Geração de embeddings
│   ├── vector_store.py          # Gerenciamento FAISS
│   └── search.py                # Interface de busca
│
├── .env.example                 # Exemplo de variáveis de ambiente
├── .gitignore                   # Arquivos ignorados pelo Git
├── requirements.txt             # Dependências Python
├── Dockerfile                   # Dockerfile para API
├── Dockerfile.chatbot           # Dockerfile para Chatbot
├── docker-compose.yml           # Orquestração Docker
└── README.md                    # Este arquivo
```

---

## 🚀 Como Executar (via Docker)

A forma mais rápida e recomendada de rodar o projeto é via Docker, que já configura todas as dependências e popula o banco de dados.

### Passo 1: Configurar Variáveis de Ambiente
Crie um arquivo `.env` na raiz (use o `.env.example` como base) e adicione sua chave:
```bash
OPENAI_API_KEY=sk-...
```

### Passo 2: Subir os Containers
```bash
docker compose up --build
```

Isso irá:
1. Instalar todas as dependências (Python 3.12).
2. Criar e popular o banco de dados SQLite (`seed.py`).
3. Iniciar a API em `http://localhost:8000`.
4. Deixar o Chatbot pronto para uso interativo.

### Passo 3: Usar o Chatbot
O chatbot roda em um container interativo. Para conversar com ele, use:
```bash
docker attach python-chatbot
```

### Passo 4: Rodar Busca Semântica
```bash
docker compose run --rm search
```

### Passo 2: Crie um ambiente virtual (recomendado)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Passo 3: Instale as dependências

```bash
pip install -r requirements.txt
```

### Passo 4: Configure as variáveis de ambiente

```bash
# Copie o arquivo de exemplo
cp .env.example .env

# Edite o arquivo .env e adicione sua chave da OpenAI
# OPENAI_API_KEY=sk-your-api-key-here
```

---

## 📚 Projeto 1: API REST com FastAPI

### Descrição

API REST para gerenciar uma biblioteca virtual com operações CRUD completas. Este projeto demonstra:

- Arquitetura em camadas (routers, models, schemas)
- Validação de dados com Pydantic v2
- ORM com SQLAlchemy 2.0
- Documentação automática com Swagger/ReDoc
- Testes unitários com pytest

### Funcionalidades

- ✅ Cadastro de livros (título, autor, data de publicação, resumo)
- ✅ Listagem de livros com paginação
- ✅ Busca por título ou autor (case-insensitive)
- ✅ Consulta de livro por ID
- ✅ Tratamento de duplicatas e erros
- ✅ Testes unitários completos

### Como executar

```bash
# Opção 1: Usando uvicorn diretamente
uvicorn q1_library_api.app.main:app --reload

# Opção 2: Usando Python
python -m q1_library_api.app.main
```

A API estará disponível em:
- **API**: http://localhost:8000
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/books` | Criar novo livro |
| GET | `/books` | Listar todos os livros (com paginação) |
| GET | `/books/search` | Buscar livros por título ou autor |
| GET | `/books/{id}` | Obter livro por ID |

### Exemplos de uso

**Criar um livro:**
```bash
curl -X POST "http://localhost:8000/books" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Clean Code",
    "autor": "Robert C. Martin",
    "data_publicacao": "2008-08-01",
    "resumo": "A handbook of agile software craftsmanship"
  }'
```

**Buscar livros:**
```bash
# Por título
curl "http://localhost:8000/books/search?titulo=clean"

# Por autor
curl "http://localhost:8000/books/search?autor=martin"
```

---

## 🤖 Projeto 2: Chatbot com LangChain

### Descrição

Chatbot interativo especializado em Python que usa GPT-4 da OpenAI via LangChain. Este projeto demonstra:

- Integração com LLMs (Large Language Models)
- Gerenciamento de memória de conversação
- Uso de prompts de sistema para definir comportamento
- Tratamento de erros de API
- Suporte multilíngue

### Funcionalidades

- ✅ Integração com GPT-4 via LangChain
- ✅ Memória de conversação (histórico da sessão)
- ✅ Respostas no idioma do usuário
- ✅ Tratamento de erros de API
- ✅ Exemplos pré-definidos de Q&A

### Como executar

```bash
# Certifique-se de que o .env está configurado com OPENAI_API_KEY

# Executar o chatbot
python q2_chatbot/chatbot.py

# Ver exemplos de Q&A
python q2_chatbot/examples.py
```

### Uso

```
You: Como criar uma lista em Python?
Bot: Para criar uma lista em Python, você usa colchetes []...

You: exit  # Para sair
```

### Comandos de saída

- `exit`
- `quit`
- `sair`

---

## 🔍 Projeto 3: Busca Semântica com FAISS

### Descrição

Sistema de busca semântica que encontra documentos relevantes usando embeddings e FAISS. Este projeto demonstra:

- Geração de embeddings com modelos de linguagem
- Indexação vetorial com FAISS
- Busca por similaridade semântica
- Persistência de índices
- Pipeline completo de busca semântica

### Funcionalidades

- ✅ Geração de embeddings com sentence-transformers
- ✅ Indexação eficiente com FAISS
- ✅ Busca por similaridade semântica (não apenas palavras-chave)
- ✅ Persistência de índice em disco
- ✅ Reconstrução automática se índice não existir

### Como executar

```bash
# Executar busca semântica com exemplos
python q3_semantic_search/search.py

# Testar módulo de embeddings
python q3_semantic_search/embeddings.py

# Testar vector store
python q3_semantic_search/vector_store.py
```

### Exemplo de uso programático

```python
from q3_semantic_search.search import semantic_search

# Realizar busca semântica
results = semantic_search("How to use decorators?", top_k=3)

for result in results:
    print(f"Rank {result['rank']}: {result['document']}")
    print(f"Score: {result['score']:.4f}\n")
```

### Como funciona

1. **Embeddings**: Textos são convertidos em vetores de 384 dimensões usando `all-MiniLM-L6-v2`
2. **Indexação**: Vetores são armazenados em um índice FAISS para busca eficiente
3. **Busca**: Query é convertida em vetor e comparada com documentos usando distância L2
4. **Resultados**: Documentos mais similares são retornados ordenados por relevância

---

## 🧪 Testes

### Executar todos os testes do Projeto 1

```bash
# Navegar para o diretório do projeto
cd q1_library_api

# Executar testes com pytest
pytest -v

# Executar com cobertura
pytest --cov=app --cov-report=html

# Voltar ao diretório raiz
cd ..
```

### Testes incluídos

- ✅ Criação de livro (201)
- ✅ Criação de livro duplicado (409)
- ✅ Payload inválido (422)
- ✅ Data inválida (422)
- ✅ Listagem de livros
- ✅ Paginação
- ✅ Busca por título
- ✅ Busca por autor
- ✅ Busca sem parâmetros (400)
- ✅ Livro não encontrado (404)

---

## 🐳 Docker

### Construir e executar com Docker Compose

```bash
# Construir as imagens
docker-compose build

# Iniciar a API (Projeto 1)
docker-compose up api

# Iniciar o chatbot (Projeto 2) - modo interativo
docker-compose run --rm chatbot

# Parar todos os serviços
docker-compose down
```

### Executar apenas a API

```bash
# Construir a imagem
docker build -t library-api .

# Executar o container
docker run -p 8000:8000 library-api
```

### Acessar a API no Docker

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs

---

## 🛠️ Tecnologias Utilizadas

### Backend & API
- **FastAPI** - Framework web moderno e rápido
- **SQLAlchemy** - ORM para Python
- **SQLite** - Banco de dados leve
- **Pydantic** - Validação de dados
- **Uvicorn** - Servidor ASGI

### IA & Machine Learning
- **OpenAI GPT-4** - Modelo de linguagem
- **LangChain** - Framework para aplicações com LLMs
- **sentence-transformers** - Geração de embeddings
- **FAISS** - Busca de similaridade vetorial

### Testes & Qualidade
- **pytest** - Framework de testes
- **pytest-asyncio** - Suporte async para pytest
- **httpx** - Cliente HTTP para testes

### DevOps
- **Docker** - Containerização
- **docker-compose** - Orquestração de containers
- **python-dotenv** - Gerenciamento de variáveis de ambiente

---

## 📝 Notas Importantes

### Projeto 1 - API
- O banco de dados SQLite é criado automaticamente em `q1_library_api/library.db`
- Os testes usam banco em memória (não afetam o banco de produção)
- Todos os endpoints têm documentação completa no Swagger

### Projeto 2 - Chatbot
- Requer chave de API da OpenAI válida
- O modelo GPT-4 pode ter custos associados ao uso
- A memória da conversação é mantida apenas durante a sessão

### Projeto 3 - Busca Semântica
- O modelo sentence-transformers é baixado automaticamente na primeira execução (~80MB)
- O índice FAISS é salvo em `faiss_index/` para reutilização
- Não requer chave de API (modelo roda localmente)

---

## 🎓 Aprendizados

Este repositório cobre conceitos importantes para desenvolvimento backend moderno com IA:

- **APIs REST**: Design, validação, documentação e testes
- **ORMs**: Modelagem de dados e queries com SQLAlchemy
- **LLMs**: Integração com modelos de linguagem e gerenciamento de contexto
- **Embeddings**: Representação vetorial de texto e busca semântica
- **Vector Stores**: Indexação e busca eficiente com FAISS
- **Containerização**: Deploy com Docker e docker-compose
- **Testes**: Testes unitários e de integração com pytest

---

## 📄 Licença

Este é um projeto de estudos pessoais. Sinta-se livre para explorar e aprender com o código.

---

**Desenvolvido com ❤️ usando Python**
