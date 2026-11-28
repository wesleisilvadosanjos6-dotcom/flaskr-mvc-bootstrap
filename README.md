# Flaskr – Versão MVC + Bootstrap + Uploads + Cálculos

Projeto baseado no tutorial oficial do Flask, adaptado conforme o roteiro de atividade prática.

## Funcionalidades implementadas

- Persistência com Flask-SQLAlchemy (models User e Post)
- Upload de avatar no registro e de imagem nos posts
- Blueprint de cálculos financeiros em memória (IRPF simplificado 2026 e 13º proporcional)
- Interface modernizada com Bootstrap 5 (navbar escura, cards, formulários)

## Como executar

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
# ou venv\Scripts\activate no Windows

pip install -r requirements.txt
export FLASK_APP=flaskr
flask run --debug
```

Acesse http://127.0.0.1:5000

## Estrutura principal

- `flaskr/models.py` – modelos SQLAlchemy
- `flaskr/auth.py` – autenticação + upload de avatar
- `flaskr/blog.py` – posts + upload de imagens
- `flaskr/calculos.py` – painel de IRPF e rescisão
- `flaskr/templates/` – templates com Bootstrap 5
- `flaskr/static/uploads/` – arquivos enviados pelos usuários
