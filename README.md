# API CRUD Películas - FastAPI 😎

Esta es una API robusta construida con **FastAPI** que permite gestionar un catálogo de películas, realizando operaciones CRUD y conectándose a una base de datos **SQL Server**.

---

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 🐍
* **Framework:** FastAPI
* **Base de Datos:** SQL Server
* **Servidor:** Uvicorn
* **Variables de Entorno:** Pydantic / Dotenv

---

## 🚀 Instalación y Configuración

Sigue estos pasos para poner en marcha el proyecto en tu entorno local:

### 1. Clonar el repositorio
```bash
git clone 

# Crear el entorno
python3 -m venv my-env

# Activar en Linux/macOS
source my-env/bin/activate

# Activar en Windows
my-env\Scripts\activate

# Dependencias

pip install -r requirements.txt

```
###  Varibales de entorno

Crear archvio .env con los siguientes datos

SERVER=
DATABASE=
USER=
PASSWORD=
DB_TRUST_CERT=

###  Ejecutar APi
```bash
uvicorn main:app --reload

```

## Autores ✒️

- **Karen Vargas** - _Trabajo Inicial_ - [KarenVargas](https://github.com/Karen11Vargas)

## Adicionalmente🎁

- Ejercicio practico del framework Django📢
- Ejecuta Localmente 😕