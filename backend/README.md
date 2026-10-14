# Iniciar Backend

## Pré-requisitos

É necessário ter o Python e o `pip` instalados para configurar o ambiente.

### 1. Instalar o pipx

Instale o `pipx` usando o `pip`:

```bash
python -m pip install --user pipx
```

Adicione o diretório de executáveis do `pipx` ao PATH, se necessário:

```bash
python -m pipx ensurepath
```

Reinicie o terminal para aplicar as alterações.

Verifique a instalação:

```bash
pipx --version
```

### 2. Instalar o UV

Instale o `uv` usando o `pipx`:

```bash
pipx install uv
```

Verifique a instalação:

```bash
uv --version
```

### 3. Instalar as dependências

Na raiz do repositório, execute:

```bash
cd backend
uv sync
```

### 4. Iniciar o servidor

```bash
uv run manage.py runserver
```

Por padrão, o servidor de desenvolvimento estará disponível em http://127.0.0.1:8000/.