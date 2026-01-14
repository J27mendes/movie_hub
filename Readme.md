# Movie Watchlist Hub API 🎬

API RESTful para gerenciamento de listas de filmes, integrada ao **The Movie Database (TMDB)**. Desenvolvida com **Django REST Framework**, focando em performance, segurança e documentação.

---

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos

* Docker e Docker Compose instalados.
* Uma conta no [TMDB](https://www.themoviedb.org/) para obter sua **API Read-Only Access Token**.

### 2. Configuração

1. Clone o repositório.
2. Crie um arquivo `.env` na raiz baseado no `.env.example`:

    ```bash
    cp .env.example .env
    ```

3. Insira sua `TMDB_API_KEY` no arquivo `.env`.

### 3. Rodando com Docker

```bash
- docker-compose up --build

- A API estará disponível em http://localhost:8000.
```

### 4. Primeiros Passos

#### Migrations

As migrations rodam automaticamente no startup do container **web**.

#### Criar Superusuário

```bash
    docker-compose exec web python manage.py createsuperuser
    - siga o passo a passo para a criação pelo terminal
    1. Username: Digite o nome (ex: Joao Silva ).
    2. Email address: Digite um e-mail válido ou deixe em branco.
    3. Password: Digite uma senha (ela não aparece enquanto você digita por segurança).
    4. Password (again): Digite a senha novamente.
    5. Pressione Enter. Você verá a mensagem: Superuser created successfully.

    - se ainda persistir dúdivas basta acessar a documentação [Django]{https://docs.djangoproject.com/en/6.0/ref/contrib/admin/}
    - na busca procurar por "createsuperuser" que faz parte da biblioteca django.contrib.auth
```

#### Acessar Documentação

Vá para:
  👉 <http://localhost:8000/api/docs/>
para testar a API via Swagger.

✨ Diferenciais Implementados

* Caching com Redis
  Detalhes de filmes são cacheados por 24h, evitando chamadas redundantes ao TMDB e melhorando a performance.

* CI/CD (GitHub Actions)
 Pipeline configurada para rodar testes automatizados e validação de ambiente a cada Push ou Pull Request.

* Throttling
  Proteção contra abusos com limite de requisições por IP (usuários anônimos) e por usuário autenticado.

* Documentação OpenAPI 3.0
  Documentação automática e interativa gerada via drf-spectacular.

* Mocks de Teste
  Testes unitários e de integração utilizam unittest.mock para garantir independência da API externa e estabilidade no CI.

* Arquitetura Escalável
  Uso de Services para isolar a lógica de integração com APIs de terceiros.

🧪 Rodando os Testes Localmente

* Para rodar a suíte de testes dentro do ambiente Docker:

```bash
   docker-compose exec web python manage.py test
```

### 📖 Documentação Interativa (Swagger)

* A API conta com documentação interativa completa via Swagger UI.

URL: <http://localhost:8000/api/docs/>

* Como testar pelo Swagger:

* Crie um usuário no endpoint /api/register/.

* Obtenha o token access em /api/token/.

* Clique no botão "Authorize" no topo da página e insira: Bearer <seu_access_token>.

* Realize buscas e gerencie sua Watchlist diretamente pela interface.

📌 Exemplos de Uso

* Registro de Usuário
Bash

curl -X POST <http://localhost:8000/api/register/> \
     -H "Content-Type: application/json" \
     -d '{"username": "seu_usuario", "password": "senha_forte", "email": "<email@exemplo.com>"}'

* Obter Token JWT
Bash

curl -X POST <http://localhost:8000/api/login/> \
     -H "Content-Type: application/json" \
     -d '{"username": "seu_usuario", "password": "senha_forte"}'

* Adicionar filme à Watchlist
* POST /api/watchlist/

JSON

{
  "tmdb_id": 603,
  "status": "planned",
  "rating": 9,
  "notes": "Um clássico absoluto."
}

* O sistema enriquece os dados automaticamente (Título, Data e Poster) via TMDB.

* Listar e Filtrar Watchlist
* Ver tudo: GET /api/watchlist/

* Filtrar por assistidos: GET /api/watchlist/?watched=true

* Filtrar por status: GET /api/watchlist/?status=watched

✅ Checklist de Entrega

✔ Dockerfile e docker-compose.yml funcionais.

✔ Persistência em PostgreSQL.

✔ Integração com API TMDB com tratamento de erros.

✔ Autenticação via JWT.

✔ Testes Automatizados com Mock.

✔ Documentação Swagger/OpenAPI.

✔ Cache com Redis.
