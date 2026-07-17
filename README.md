# Diário Inteligente API

API REST desenvolvida em Python (Flask) para gerenciamento de anotações pessoais,
com classificação automática de sentimento via um módulo de IA leve (análise léxica),
sem dependência de serviços externos ou chaves de API pagas.

Projeto desenvolvido para fins de estudo e portfólio, aplicando os conceitos de:
API, API REST, API RESTful e CRUD.

## Arquitetura

O projeto segue separação de responsabilidades em camadas:

- `app.py` — ponto de entrada da aplicação
- `database.py` — camada de acesso a dados (SQLite), com as operações de CRUD
- `routes.py` — camada de rotas REST (Blueprint do Flask)
- `ai_sentiment.py` — módulo de IA para análise de sentimento do texto

## Como executar

```bash
pip install -r requirements.txt
python app.py
```

A API sobe em `http://127.0.0.1:5000`.

## Endpoints
```
| Método | Rota           | Descrição                          |
|--------|----------------|-------------------------------------|
| POST   | /notas         | Cria uma nova nota                  |
| GET    | /notas         | Lista todas as notas                |
| GET    | /notas/{id}    | Busca uma nota específica           |
| PUT    | /notas/{id}    | Atualiza uma nota existente         |
| DELETE | /notas/{id}    | Remove uma nota                     |
```
### Exemplo de requisição (POST)

Corpo (JSON):
```json
{
  "titulo": "Meu dia",
  "conteudo": "Hoje foi um dia incrível, estou muito feliz!"
}
```

Resposta (201 Created):
```json
{
  "id": 1,
  "titulo": "Meu dia",
  "conteudo": "Hoje foi um dia incrível, estou muito feliz!",
  "sentimento": "positivo",
  "data_criacao": "2026-07-17T15:13:42.602452"
}
```

## Análise de sentimento

Ao criar ou atualizar uma nota, o campo `conteudo` é automaticamente analisado
pelo módulo `ai_sentiment.py`, que classifica o texto como `positivo`, `negativo`
ou `neutro` com base em um dicionário de palavras-chave (análise léxica de NLP).

## Status codes utilizados

- `200 OK` — sucesso em leitura/atualização
- `201 Created` — recurso criado com sucesso
- `204 No Content` — sucesso sem corpo de resposta (DELETE)
- `400 Bad Request` — dados inválidos ou ausentes
- `404 Not Found` — recurso não encontrado

## Tecnologias

- Python 3
- Flask
- SQLite