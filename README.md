# CulturApp

CulturApp es una aplicación web para **explorar, registrar y visualizar eventos culturales** en Medellín.

---

## Integrantes

- **Sara Rúa García** 
- **Santiago Gómez**
- **Nicolás Rendón**
---

El proyecto está dividido en dos partes principales:

1. **Backend:** API REST construida con **Flask** (Python) y base de datos SQL.
2. **Frontend:** Aplicación **Vue 3** que consume la API y muestra eventos en tablas y en un mapa interactivo. **FastAPI** (Python) y base de datos SQL Server.
2. **Frontend:** Aplicación **Vue 3** (con Vite) que consume la API y muestra eventos en tablas y en un mapa interactivo.

---

## Tecnologías

- Backend: Python, FastAPI, SQLAlchemy, PyODBC
- Base de datos: SQL Server (u otra compatible)
- Frontend: Vue 3, Vite, Tailwind CSS, Leaflet (para mapas)
- Comunicación: Axios para consumo de API
- Gestión de dependencias: npm / pip

---

## Requisitos previos

Antes de empezar, asegúrate de tener instalado:

1. **Node.js** (v16 o superior) y **npm**
2. **Python** (v3.9 o superior)
3. **SQL Server** (o base de datos compatible)
4. Navegador moderno (Chrome, Edge, Firefox)

---

## Instalación y configuración

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/sararuaga/CulturApp.git
cd CulturApp
```

---

### 2️⃣ Configurar el backend (FastAPI)

1. Crear un **entorno virtual**:

```bash
python -m venv venv
```

2. Activar el entorno:

- Windows:

```bash
venv\Scripts\activate
```

- macOS/Linux:

```bash
source venv/bin/activate
```

3. Instalar dependencias de Python:

```bash
pip install -r requirements.txt
```

> **Nota:** `requirements.txt` debe incluir al menos:
> ```
> Flask
> Flask-Cors
> SQLAlchemy
> pyodbc  # si usas SQL Server
> ```

4. Configurar la base de datos:

- Edita el archivo de conexión a la base de datos en `app/config.py`.
- Ejemplo:

```python
DATABASE_URL = "mssql+pyodbc://usuario:contraseña@localhost/SuBaseDatos?driver=ODBC+Driver+17+for+SQL+Server"
```

5. Ejecutar el backend:

```bash
python run.py
```

- Por defecto correrá en `http://localhost:5000`.

---

### 3️⃣ Configurar el frontend (Vue 3)

1. Entrar a la carpeta del frontend:

```bash
cd src
```

2. Instalar dependencias:

```bash
npm install
```

> Asegúrate de tener **axios**, **vue-router**, **leaflet** y **tailwindcss** instalados.

```bash
npm install axios vue-router leaflet tailwindcss
```

3. Ejecutar el frontend:

```bash
npm run dev
```

- Por defecto se abrirá en `http://localhost:5173`.
- Debe conectarse automáticamente al backend en `http://localhost:5000`.

---

## Estructura del proyecto

```
CulturApp/
│
├─ src/
│  ├─ api.js          # Configuración de Axios
│  ├─ main.js         # Entrada de Vue
│  ├─ App.vue
│  ├─ views/          # Vistas del frontend
│  │   ├─ HomeView.vue
│  │   ├─ MapaView.vue
│  │   ├─ AgregarEventoView.vue
│  │   ├─ PerfilView.vue
│  │   ├─ LoginView.vue
│  │   └─ RegisterView.vue
│  └─ router/
│      └─ index.js
│
├─ app/               # Backend Flask
│  ├─ models.py
│  ├─ controllers/
│  ├─ run.py
│  └─ config.py
│
├─ package.json       # Configuración de frontend
├─ requirements.txt   # Dependencias de Python
└─ README.md
```

---

## Uso

1. Ejecuta primero el **backend**: `python run.py`
2. Ejecuta luego el **frontend**: `npm run dev`
3. Abre tu navegador en `http://localhost:5173` para ver la app.
4. Funcionalidades:
   - Registrarte e iniciar sesión.
   - Ver eventos en el **mapa** y en la **tabla de próximos eventos**.
   - Agregar eventos desde el formulario o desde el mapa.
   - Visualizar tu perfil y cerrar sesión.

---

## Notas importantes

- Todos los eventos se guardan en la **base de datos** y se muestran en la app automáticamente.
- No se usa **localStorage** para guardar datos permanentes.
- Si cambias el **puerto del backend** o la URL, actualiza `src/api.js`:

```js
import axios from "axios";

export const api = axios.create({
  baseURL: "http://localhost:5000",
});
```

- Para producción, asegúrate de configurar correctamente **CORS** y la base de datos.

---

## Dependencias principales

- Frontend: `vue`, `vue-router`, `axios`, `leaflet`, `tailwindcss`
- Backend: `Flask`, `Flask-Cors`, `SQLAlchemy`, `pyodbc`

---
