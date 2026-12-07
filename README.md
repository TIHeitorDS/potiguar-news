# Potiguar News

[![CI](https://github.com/TIHeitorDS/potiguar-news/actions/workflows/ci.yml/badge.svg)](https://github.com/TIHeitorDS/potiguar-news/actions/workflows/ci.yml)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=TIHeitorDS_potiguar-news&metric=alert_status)](https://sonarcloud.io/dashboard?id=TIHeitorDS_potiguar-news)
[![Coverage](https://sonarcloud.io/api/project_badges/measure?project=TIHeitorDS_potiguar-news&metric=coverage)](https://sonarcloud.io/dashboard?id=TIHeitorDS_potiguar-news)

## Visão Geral

Esta API disponibiliza as operações CRUD (criação, leitura, atualização e remoção) de notícias, incluindo suporte opcional a upload de imagens e documentação interativa via Swagger.

Projeto final da disciplina de Manutenção de Software (UFERSA, Pau dos Ferros), ministrada pelo professor José Ferdinandy Silva Chagas.

## Integrantes

| Nome                        | Matrícula  |
| :-------------------------- | :--------- |
| Allyson da Silva Felix      | 2023011215 |
| Jhoan Fernandes de Oliveira | 2026010086 |
| Heitor Claudino Dantas      | 2026022672 |
| Luis Felipe Lima Tomaz      | 2022010487 |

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

### Variáveis de ambiente

| Variável               | Padrão                       | Descrição                                                              |
| :--------------------- | :--------------------------- | :--------------------------------------------------------------------- |
| `DJANGO_SECRET_KEY`    | chave aleatória por execução | Defina um valor fixo e secreto em produção (nunca versionar)           |
| `DJANGO_DEBUG`         | `False`                      | Use `DJANGO_DEBUG=True` apenas em desenvolvimento local                |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1,[::1]`  | Lista separada por vírgulas dos hosts permitidos (ex.: IP do servidor) |
| `DJANGO_DB_PATH`       | `db.sqlite3` na raiz         | Caminho do arquivo SQLite (no container usa `/app/data/db.sqlite3`)    |

### Executando com Docker Compose

```bash
# 1. Criar arquivo de variáveis de ambiente local
cp .env.example .env

# 2. Criar as pastas de dados (se o Docker as criar, ficam com o root e a aplicação não sobe)
mkdir -p data media

# 3. Construir a imagem e subir o container em segundo plano
docker compose up -d --build

# 4. Acompanhar status e logs
docker compose ps
docker compose logs -f web
```

Os dados do banco SQLite e os arquivos enviados ficam persistidos nos diretórios `./data` e `./media`, e o container é configurado com `restart: unless-stopped`.

---

## Model `News`

| Campo          | Tipo Django     | Obrigatório | Detalhes                                                                                    |
| :------------- | :-------------- | :---------: | :------------------------------------------------------------------------------------------ |
| `id`           | `BigAutoField`  | Automático  | Chave primária gerada automaticamente                                                       |
| `published_at` | `DateTimeField` |    Não\*    | Padrão `timezone.now` (preenchido automaticamente se omitido, mas aceita valor customizado) |
| `title`        | `CharField`     |     Sim     | Máximo de **100** caracteres                                                                |
| `subtitle`     | `CharField`     |     Sim     | Máximo de **110** caracteres                                                                |
| `content`      | `TextField`     |     Sim     | Texto completo da notícia                                                                   |
| `image`        | `ImageField`    |     Não     | Opcional (`blank=True, null=True`); arquivos salvos em `media/news/`                        |

---

## Endpoints da API

URL base local: `http://127.0.0.1:8000`

| Método   | Endpoint      | Descrição                                            | Status de Sucesso |
| :------- | :------------ | :--------------------------------------------------- | :---------------- |
| `GET`    | `/news/`      | Lista todas as notícias (mais recentes primeiro)     | `200 OK`          |
| `POST`   | `/news/`      | Cria uma nova notícia                                | `201 Created`     |
| `GET`    | `/news/{id}/` | Retorna os detalhes de uma notícia pelo ID           | `200 OK`          |
| `PUT`    | `/news/{id}/` | Atualiza todos os campos obrigatórios de uma notícia | `200 OK`          |
| `PATCH`  | `/news/{id}/` | Atualiza parcialmente os campos enviados             | `200 OK`          |
| `DELETE` | `/news/{id}/` | Remove uma notícia pelo ID                           | `204 No Content`  |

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

---

## Pylint

O `pylint` (com o plugin `pylint-django`, configurado em `.pylintrc`) verifica a qualidade e os padrões do código considerando as particularidades do Django e do Django REST Framework.

O limite de linha foi definido em 88 caracteres porque esse é o padrão do `black` — assim o `pylint` não acusa erro em linhas que o próprio formatador ajustou. Pastas como `migrations`, `venv` e `.venv` são ignoradas por conterem código gerado automaticamente ou dependências externas, e avisos como docstrings obrigatórias e poucas funções públicas foram desativados porque classes do Django (`Meta`, serializers e views simples) costumam ser curtas e diretas. Já as fixtures do `pytest` foram movidas para `news/conftest.py` para evitar falsos positivos de sombreamento de variáveis nos testes sem precisar desligar essa checagem no restante do projeto.

Para rodar manualmente na raiz do projeto:

```bash
pylint config news manage.py
```

---

## Pre-commit

O `pre-commit` (configurado em `.pre-commit-config.yaml`) roda verificações automáticas antes de cada commit para garantir que ninguém suba código fora do padrão, sem formatação ou com problemas simples como espaços sobrando, arquivos sem quebra de linha final ou chaves privadas expostas.

Para formatar o código e organizar os imports, o projeto usa `black` e `isort`, com o `isort` configurado no perfil do `black` para que os dois não entrem em conflito ao quebrar linhas de import. O `pylint` também roda como hook em um ambiente isolado, por isso recebeu `pillow`, `pytest` e `pytest-django` em suas dependências adicionais para conseguir validar também o campo de imagem e os arquivos de teste sem erro de importação.

Para ativar os hooks no repositório local e testar em todos os arquivos:

```bash
pre-commit install
pre-commit run --all-files
```

---

## SonarQube

O projeto usa o SonarQube Cloud (`sonarcloud.io`, configurado em `sonar-project.properties`) para inspeção contínua de bugs, vulnerabilidades e code smells. A escolha pelo SonarQube Cloud se deu por integrar diretamente com o GitHub Actions sem exigir servidor próprio. Para usar um SonarQube Server, é preciso descomentar a linha `SONAR_HOST_URL` no workflow, cadastrar o secret correspondente e ajustar o `sonar-project.properties`.

Na configuração, `sonar.exclusions` deixa de fora as migrações e os ambientes virtuais, para o scanner não avaliar código gerado automaticamente ou de terceiros. O `coverage.xml` gerado pelo `pytest-cov` alimenta a métrica de cobertura no painel, e `sonar.qualitygate.wait=true` faz a análise aguardar o resultado do Quality Gate para barrar o pipeline caso a qualidade caia.

Os resultados da análise podem ser acompanhados diretamente no [painel do projeto no SonarQube Cloud](https://sonarcloud.io/dashboard?id=TIHeitorDS_potiguar-news) (vinculado à organização `tiheitords` / chave `TIHeitorDS_potiguar-news`), autenticado no GitHub Actions via secret `SONAR_TOKEN`.

---

## Integração Contínua (CI)

O pipeline de CI é o job `ci` de `.github/workflows/ci.yml`. Ele roda automaticamente em `push` e `pull_request` para a branch `main`, aceita disparo manual (`workflow_dispatch`) e chamada por outro workflow (`workflow_call`). É executado na infraestrutura do GitHub (`ubuntu-latest`); apenas o deploy usa o runner `self-hosted`.

O workflow clona o repositório com histórico completo (`fetch-depth: 0`) para que o SonarQube consiga rastrear alterações por commit, prepara o Python 3.12 com as dependências do `requirements.txt` e executa em sequência: `pre-commit` com `pylint`, `pytest` gerando o `coverage.xml` e, por fim, o scan do SonarQube. Se qualquer etapa falhar, o workflow é interrompido imediatamente.

---

## Entrega Contínua (CD) com Docker na EC2

### Pré-requisitos

- Servidor Linux com Docker, plugin Docker Compose, `rsync` e um GitHub Actions Runner `self-hosted` registrado no repositório.
- Usuário do runner com UID 1000 (o mesmo do usuário do container) e permissão para executar o Docker via `sudo` sem senha.
- Porta da aplicação liberada no firewall ou Security Group.

Configurações em _Settings > Secrets and variables > Actions_:

| Nome                   | Tipo     | Uso                                                      |
| :--------------------- | :------- | :------------------------------------------------------- |
| `SONAR_TOKEN`          | Secret   | Autenticação no SonarQube Cloud                          |
| `DJANGO_SECRET_KEY`    | Secret   | Chave secreta do Django em produção                      |
| `DEPLOY_DIR`           | Variable | Diretório de implantação                                 |
| `APP_PORT`             | Variable | Porta publicada (padrão: `8000`)                         |
| `DJANGO_DEBUG`         | Variable | Modo de depuração (padrão: `False`)                      |
| `DJANGO_ALLOWED_HOSTS` | Variable | IP ou domínio do servidor, mais `localhost`              |

### Etapas do deploy

Após a aprovação do job `ci` na branch `main` (via `push` ou `workflow_dispatch`), o job `cd` em `.github/workflows/ci.yml` executa o deploy containerizado no runner `self-hosted` da EC2:

1. Sincroniza o código aprovado para `DEPLOY_DIR` (padrão: `$HOME/potiguar-news`), preservando `data/`, `media/` e `.env` (e migrando um eventual `db.sqlite3` legado para `data/db.sqlite3`).
2. Gera o `.env` a partir dos secrets/variáveis do GitHub (`DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`).
3. Encerra qualquer processo legado do servidor fora de container (caso exista).
4. Constrói a nova imagem e sobe o container via `docker compose up -d --build --force-recreate --remove-orphans`, expondo na porta `APP_PORT` (padrão: `8000`), e remove imagens órfãs antigas. Como o container é gerenciado pelo daemon Docker com `restart: unless-stopped`, a nova versão permanece em execução após o término do pipeline e sobrevive a reinicializações da instância.
5. Verifica a aplicação com uma requisição a `http://localhost:APP_PORT/news/`; se ela não responder com sucesso, o job falha. Por isso, `DJANGO_ALLOWED_HOSTS` precisa incluir `localhost`.
