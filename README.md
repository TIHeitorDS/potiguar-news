# Potiguar News

## Visão Geral

Esta API disponibiliza as operações CRUD (criação, leitura, atualização e remoção) de notícias, incluindo suporte opcional a upload de imagens e documentação interativa via Swagger.

---

## Como Executar o Projeto Localmente

Após baixar as alterações (`git pull`), siga os comandos correspondentes ao seu sistema operacional para configurar o ambiente virtual, instalar as dependências (incluindo o `Pillow`), aplicar as migrações e iniciar o servidor.

### Linux ou macOS

```bash
# 1. Criar e ativar o ambiente virtual (caso ainda não tenha)
python3 -m venv .venv
source .venv/bin/activate

# 2. Instalar / atualizar dependências (inclui Pillow)
pip install -r requirements.txt

# 3. Aplicar migrações no banco de dados
python manage.py migrate

# 4. Executar o servidor de desenvolvimento
python manage.py runserver
```
### Windows (PowerShell)

```powershell
# 1. Criar e ativar o ambiente virtual (caso ainda não tenha)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar / atualizar dependências (inclui Pillow)
pip install -r requirements.txt

# 3. Aplicar migrações no banco de dados
python manage.py migrate

# 4. Executar o servidor de desenvolvimento
python manage.py runserver
```

### Windows (Prompt de Comando / CMD)

```bat
:: 1. Criar e ativar o ambiente virtual (caso ainda não tenha)
python -m venv .venv
.venv\Scripts\activate.bat

:: 2. Instalar / atualizar dependências (inclui Pillow)
pip install -r requirements.txt

:: 3. Aplicar migrações no banco de dados
python manage.py migrate

:: 4. Executar o servidor de desenvolvimento
python manage.py runserver
```

---

## Model `News`

| Campo | Tipo Django | Obrigatório | Detalhes |
| :--- | :--- | :---: | :--- |
| `id` | `BigAutoField` | Automático | Chave primária gerada automaticamente |
| `published_at` | `DateTimeField` | Não* | Padrão `timezone.now` (preenchido automaticamente se omitido, mas aceita valor customizado) |
| `title` | `CharField` | Sim | Máximo de **100** caracteres |
| `subtitle` | `CharField` | Sim | Máximo de **110** caracteres |
| `content` | `TextField` | Sim | Texto completo da notícia |
| `image` | `ImageField` | Não | Opcional (`blank=True, null=True`); arquivos salvos em `media/news/` |

---

## Endpoints da API

URL base local: `http://127.0.0.1:8000`

| Método | Endpoint | Descrição | Status de Sucesso |
| :--- | :--- | :--- | :--- |
| `GET` | `/news/` | Lista todas as notícias (mais recentes primeiro) | `200 OK` |
| `POST` | `/news/` | Cria uma nova notícia | `201 Created` |
| `GET` | `/news/{id}/` | Retorna os detalhes de uma notícia pelo ID | `200 OK` |
| `PUT` | `/news/{id}/` | Atualiza todos os campos obrigatórios de uma notícia | `200 OK` |
| `PATCH` | `/news/{id}/` | Atualiza parcialmente os campos enviados | `200 OK` |
| `DELETE` | `/news/{id}/` | Remove uma notícia pelo ID | `204 No Content` |

> **Permissões**: Atualmente o `NewsViewSet` utiliza `AllowAny` (acesso público, sem exigência de autenticação).

## Testes Automatizados

Foi adotado o `pytest` com `pytest-django`, já configurados nas dependências e em `pytest.ini`, para validar o comportamento do projeto de forma automatizada e repetível sem depender do banco de dados local ou de um servidor em execução. Os testes ficam junto ao app `news` e exercitam o modelo e a API.

A cobertura verifica a ordenação das notícias por data de publicação, a data padrão e a representação do modelo, além das operações de listagem, criação, consulta, atualização parcial/completa e remoção. Também valida campos obrigatórios e os limites de tamanho de título e subtítulo. O objetivo é detectar regressões nas regras centrais do CRUD e nas validações expostas pela API.

Com as dependências instaladas, execute na raiz do projeto:

```bash
pytest
```

Para executar somente os testes do app `news`:

```bash
pytest news/tests.py
```

### Exemplos de Requisições

#### Criar notícia sem imagem (`application/json`)

```bash
curl -X POST http://127.0.0.1:8000/news/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Potiguar News entra no ar",
    "subtitle": "Novo portal reúne notícias locais e regionais",
    "content": "O portal Potiguar News iniciou suas operações com cobertura diária."
  }'
```

#### Criar notícia com imagem (`multipart/form-data`)

```bash
curl -X POST http://127.0.0.1:8000/news/ \
  -F "title=Festival cultural em Natal" \
  -F "subtitle=Programação gratuita acontece neste fim de semana" \
  -F "content=O evento contará com música, gastronomia e exposições." \
  -F "image=@/caminho/para/imagem.jpg"
```

#### Atualização parcial (`PATCH`)

```bash
curl -X PATCH http://127.0.0.1:8000/news/1/ \
  -H "Content-Type: application/json" \
  -d '{"subtitle": "Subtítulo atualizado da matéria"}'
```

#### Remoção (`DELETE`)

```bash
curl -X DELETE http://127.0.0.1:8000/news/1/
```

---

## Swagger e Painel Administrativo

Com o servidor em execução (`runserver`):

- **Swagger UI**: `http://127.0.0.1:8000/swagger/`
- **Schema OpenAPI**: `http://127.0.0.1:8000/schema/`
- **Django Admin**: `http://127.0.0.1:8000/admin/`
