# YaUS

**YaUS** (*Yet Another URL Shortener*) é uma aplicação web simples para encurtar URLs. Ela gera um identificador alfanumérico de seis caracteres, armazena o vínculo no PostgreSQL e redireciona quem acessa o caminho curto para a URL original.

## Funcionalidades

- Formulário web para criar URLs curtas.
- Redirecionamento por meio de `/<codigo>`.
- Persistência no PostgreSQL com SQLAlchemy.
- Criação automática da tabela `urlpointer` na inicialização.
- Ambiente pronto para execução com Docker Compose.

## Tecnologias

- Python 3.12 ou superior
- Flask
- SQLAlchemy
- PostgreSQL
- Poetry
- Docker e Docker Compose

## Configuração

Crie o arquivo de variáveis de ambiente a partir do exemplo:

```bash
cp .env.example .env
```

As variáveis utilizadas são:

| Variável | Descrição | Exemplo no Docker |
| --- | --- | --- |
| `POSTGRES_DB` | Nome do banco de dados | `app` |
| `POSTGRES_USER` | Usuário do PostgreSQL | `postgres` |
| `POSTGRES_PASSWORD` | Senha do usuário | `change-me` |
| `POSTGRES_HOST` | Host do banco | `postgres` |
| `POSTGRES_PORT` | Porta do banco | `5432` |
| `FLASK_PORT` | Porta exposta pela aplicação | `5000` |

Para desenvolvimento local, com o PostgreSQL executando na sua máquina, altere `POSTGRES_HOST` para `localhost`. Mantenha `postgres` ao usar Docker Compose, pois esse é o nome do serviço do banco na rede dos contêineres.

## Build e execução com Docker

Com Docker e o plugin Docker Compose instalados, crie o arquivo `.env` conforme a seção anterior e execute:

```bash
docker compose up --build
```

O comando cria a imagem da aplicação, inicia o PostgreSQL, aguarda a verificação de saúde do banco e então inicia o Flask. Acesse `http://localhost:5000` — ou a porta definida em `FLASK_PORT`.

Para executar em segundo plano:

```bash
docker compose up --build -d
```

Para interromper os serviços:

```bash
docker compose down
```

Os dados do PostgreSQL ficam no volume nomeado `postgres_data`; portanto, `docker compose down` não os remove.

## Desenvolvimento local

### Pré-requisitos

- Python 3.12+
- Poetry
- Uma instância acessível do PostgreSQL

Instale as dependências do projeto:

```bash
poetry install
```

Configure `.env` com as credenciais do banco. Por exemplo, para um PostgreSQL local:

```dotenv
POSTGRES_DB=app
POSTGRES_USER=postgres
POSTGRES_PASSWORD=change-me
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
FLASK_PORT=5000
```

### Rodar o Flask pelo terminal

Na raiz do repositório, execute:

```bash
docker compose up postgres -d
```

```bash
poetry run flask --app main.py run --debug --host 0.0.0.0 --port 5000
```

O parâmetro `--debug` recarrega a aplicação após alterações no código. Abra `http://localhost:5000` no navegador. Para usar outra porta, ajuste tanto `--port` quanto `FLASK_PORT` caso queira manter a configuração documentada consistente.

> A aplicação chama `init_db()` ao iniciar, criando a tabela necessária se ela ainda não existir. O banco precisa estar disponível antes de executar o Flask.

## Como usar

1. Abra a página inicial.
2. Informe a URL completa que deseja encurtar.
3. Envie o formulário e copie a URL curta retornada.
4. Acesse a URL curta para ser redirecionado ao destino original.

## Estrutura do projeto

```text
main.py                         Rotas Flask e geração de códigos curtos
core/db.py                      Configuração do SQLAlchemy e conexão PostgreSQL
models/urlpointer.py            Modelo da tabela de URLs
repos/urlpointer_repository.py  Operações de persistência do modelo
templates/index.html             Interface web
Dockerfile                      Imagem da aplicação
compose.yaml                    Serviços da aplicação e PostgreSQL
```

## Observações

- Os códigos curtos possuem seis caracteres alfanuméricos e são verificados antes da gravação para evitar colisões já existentes.
- A URL informada pelo usuário é armazenada e redirecionada como recebida; use URLs completas, por exemplo `https://exemplo.com`.
