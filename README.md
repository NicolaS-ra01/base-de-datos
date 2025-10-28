#  CulturApp

**CulturApp** es una aplicación web interactiva que permite **explorar, crear y visualizar eventos culturales en la ciudad de Medellín**.  
Está diseñada para fomentar la participación ciudadana y el descubrimiento de actividades culturales locales.

---

##  Características principales

-  **Mapa interactivo (Leaflet):**
  - Permite seleccionar puntos del mapa para crear eventos.
  - Los eventos se almacenan localmente (LocalStorage).
  - Cada marcador contiene nombre, descripción, fecha y hora.

-  **Vista de Próximos Eventos:**
  - Muestra todos los eventos registrados en una tabla.
  - Se actualiza al recargar la página.
  
-  **Gestión de usuario básica:**
  - Acceso al perfil del usuario.
  - Solo los usuarios autenticados pueden crear eventos.

-  **Interfaz moderna y responsive:**
  - Colores cálidos y amigables.
  - Diseño simple y claro, con transiciones suaves y estructura intuitiva.

---

##  Tecnologías utilizadas

- **Vue 3 (Composition API)**
- **Leaflet.js** (para el mapa interactivo)
- **Vite** (entorno de desarrollo rápido)
- **HTML5 + CSS3**
- **LocalStorage** (para persistencia local de eventos)

---

##  Estructura del proyecto

CulturApp/
│
├── src/
│ ├── assets/ # Recursos estáticos (imágenes, íconos, etc.)
│ ├── components/ # Componentes reutilizables
│ ├── views/
│ │ ├── HomeView.vue # Página principal con próximos eventos
│ │ ├── MapaView.vue # Vista del mapa cultural
│ │ ├── PerfilView.vue # Perfil de usuario
│ ├── router/
│ │ └── index.js # Configuración de rutas
│ ├── App.vue # Componente raíz
│ └── main.js # Punto de entrada principal
│
├── package.json
├── vite.config.js
└── README.md


---

##  Instalación y ejecución

Sigue estos pasos para ejecutar el proyecto localmente:

### 1. Clonar el repositorio
```bash
git clone https://github.com/sararuaga/Culturapp.git

cd Culturapp

npm install

npm run dev

 Cómo funciona

En el Mapa Cultural, haz clic sobre cualquier punto del mapa.

Se abrirá un formulario donde podrás ingresar:

Nombre del evento

Descripción

Fecha y hora

El evento se guardará automáticamente en el almacenamiento local.

En la vista de Inicio, podrás ver la tabla con todos los eventos registrados.
