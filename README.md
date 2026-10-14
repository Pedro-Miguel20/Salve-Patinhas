# Salve-Patinhas
Salve Patinhas 

O Salve Patinhas é um projeto que visa dar apoio, por meio de uma solução tecnológica, aos que se importam e entregam suas energias ao ativismo animal.

# Versionamento local do Monorepo

Caso queira puxar apenas uma das pasta, por exemplo ./frontend você pode utilizar os comandos a seguir:

```bash

git clone git clone https://github.com/Pedro-Miguel20/Salve-Patinhas salve-patinhas

cd salve-patinhas

git sparse-checkout init --cone

git sparse-checkout set backend # ou o folder específico, exemplo: frontend

git checkout develop #branch

```