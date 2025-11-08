<template>
  <div class="map-page-container">
    <div class="header text-center mb-6">
      <h1 class="text-4xl font-bold text-orange-600">Mapa de Eventos</h1>
      <p class="text-gray-600">Haz clic en cualquier lugar del mapa para proponer un nuevo evento cultural.</p>
    </div>

    <!-- Formulario Modal para Crear Evento -->
    <transition name="fade">
      <div v-if="showForm" class="fixed inset-0 bg-black bg-opacity-60 z-[1000] flex justify-center items-center">
        <div class="bg-white p-6 rounded-lg shadow-xl w-full max-w-md">
          <h3 class="text-2xl font-bold mb-4 text-gray-800">Crear Nuevo Evento</h3>
          <form @submit.prevent="saveEvent">
            <input v-model="form.titulo" type="text" placeholder="Título del evento" class="w-full p-2 mb-3 border rounded" required />
            <textarea v-model="form.descripcion" placeholder="Describe el evento..." class="w-full p-2 mb-3 border rounded" required></textarea>
            <div class="grid grid-cols-2 gap-4">
              <input v-model="form.fecha" type="date" class="w-full p-2 border rounded" required />
              <input v-model="form.hora" type="time" class="w-full p-2 border rounded" />
            </div>
            <div class="flex justify-end mt-5">
              <button type="button" @click="cancelEvent" class="bg-gray-500 text-white px-4 py-2 rounded mr-2 hover:bg-gray-600">
                Cancelar
              </button>
              <button type="submit" class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
                Guardar Evento
              </button>
            </div>
          </form>
        </div>
      </div>
    </transition>

    <!-- Mapa principal -->
    <LMap
      ref="map"
      :zoom="zoom"
      :center="userPosition"
      style="height: 75vh; width: 100%; z-index: 1; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.2);"
      @click="agregarEvento"
    >
      <LTileLayer
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        attribution="© OpenStreetMap contributors"
      />

      <!-- Marcador del usuario -->
      <LMarker :lat-lng="userPosition">
        <LPopup>📍 Estás aquí</LPopup>
      </LMarker>

      <!-- Marcadores de eventos -->
      <LMarker v-for="evento in eventos" :key="evento.id" :lat-lng="[evento.latitud, evento.longitud]" v-if="evento.latitud && evento.longitud">
        <LPopup>
          <strong>{{ evento.titulo }}</strong><br />
          {{ evento.descripcion_corta }}
        </LPopup>
      </LMarker>
    </LMap>

  </div>
</template>

<script setup>
import "leaflet/dist/leaflet.css";
import { ref, onMounted } from 'vue';
import L from 'leaflet';
import { api } from '../api';
import { LMap, LTileLayer, LMarker, LPopup } from "@vue-leaflet/vue-leaflet";

// --- CORRECCIÓN PARA ÍCONOS DE LEAFLET ---
// Arregla un problema común con Vite donde los íconos de los marcadores no se encuentran.
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png',
  iconUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png',
  shadowUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png',
});

const userPosition = ref([6.25184, -75.56359]); // Iniciar con una posición por defecto
const eventos = ref([]);
const zoom = ref(13);
const showForm = ref(false);

const form = ref({
  titulo: "",
  descripcion: "",
  fecha: "",
  hora: "",
  latitud: null,
  longitud: null,
});

const obtenerUbicacion = () => {
  if (!navigator.geolocation) {
    alert("Tu navegador no soporta geolocalización");
    // Se mantiene la posición por defecto
    return;
  }

  navigator.geolocation.getCurrentPosition(
    (pos) => {
      userPosition.value = [pos.coords.latitude, pos.coords.longitude];
    },
    () => {
      alert("No se pudo obtener tu ubicación. Mostrando ubicación por defecto.");
      // Se mantiene la posición por defecto
    }
  );
};

const agregarEvento = (e) => {
  // Verifica si el usuario está autenticado
  const currentUser = localStorage.getItem("currentUser");
  if (!currentUser) {
    alert("Debes iniciar sesión para crear un evento.");
    return;
  }
  
  // Preparamos el formulario con las coordenadas y lo mostramos
  form.value.latitud = e.latlng.lat;
  form.value.longitud = e.latlng.lng;
  showForm.value = true;
};

const saveEvent = async () => {
  try {
    const currentUser = JSON.parse(localStorage.getItem("currentUser"));
    if (!currentUser || !currentUser.id) {
      alert("Error de autenticación. Por favor, inicia sesión de nuevo.");
      return;
    }

    const response = await api.post("/api/events/", {
      ...form.value,
      creado_por: currentUser.id,
      ubicacion: `Desde el mapa: ${form.value.latitud}, ${form.value.longitud}`
    });

    // Añadimos el nuevo evento a la lista para que aparezca en el mapa
    eventos.value.push(response.data);
    alert("✅ Evento creado con éxito.");
    cancelEvent(); // Cierra y resetea el formulario

  } catch (err) {
    console.error("Error al guardar el evento:", err);
    alert(err.response?.data?.detail || "Ocurrió un error al guardar el evento.");
  }
};

const cancelEvent = () => {
  showForm.value = false;
  form.value = {
    titulo: "",
    descripcion: "",
    fecha: "",
    hora: "",
    latitud: null,
    longitud: null,
  };
};

const cargarEventos = async () => {
  try {
    const response = await api.get("/api/events");
    eventos.value = response.data;
  } catch (err) {
    console.error("Error al cargar eventos:", err);
  }
};

onMounted(() => {
  obtenerUbicacion();
  cargarEventos();
});
</script>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
}

.map-page-container {
  padding: 2rem;
  text-align: center;
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
}

.header {
  margin-bottom: 1.5rem;
}

.header h1 {
  font-size: 2.5rem;
  font-weight: bold;
  color: #f97316;
}
</style>
