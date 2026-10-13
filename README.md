# Salve-Patinhas
Salve Patinhas 

O Salve Patinhas é um projeto que visa dar apoio, por meio de uma solução tecnológica, aos que se importam e entregam suas energias ao ativismo animal.

# Versionamento local do Monorepo

Caso queira puxar apenas uma das pasta, por exemplo ./frontend você pode utilizar os comandos a seguir:

```bash

git remote add origin <URL_PROJETO_GITHUB>

git sparse-checkout init --cone

git sparse-checkout set backend # ou o folder específico, exemplo: frontend

git pull origin develop #branch

```


# Iniciar Backend

Precisa ter o UV instalado.

```bash

cd backend
uv sync
uv run manage.py runserver

```


# Iniciar Frontend

Precisa ter o pnpm instalado.

```bash

cd frontend
pnpm install
pnpm run dev

```
