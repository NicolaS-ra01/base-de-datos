<template>
  <div class="relative w-full h-full">
    <!-- Botón para abrir/cerrar menú -->
    <button
      @click="toggleMenu"
      class="absolute top-4 right-4 z-50 bg-blue-600 text-white p-3 rounded-full shadow-lg hover:bg-blue-700 transition-transform transform hover:scale-110"
    >
      ☰
    </button>

    <!-- Menú lateral derecho -->
    <transition name="slide-right">
      <div
        v-if="menuOpen"
        class="fixed top-0 right-0 w-64 h-full bg-white shadow-lg z-40 p-5 overflow-y-auto"
      >
        <h2 class="text-xl font-bold mb-3 text-blue-700">Opciones</h2>
        <ul class="space-y-3">
          <li>
            <button
              @click="centerOnUser"
              class="bg-blue-600 text-white px-4 py-2 rounded-lg w-full hover:bg-blue-700"
            >
              📍 Mi ubicación
            </button>
          </li>
          <li>
            <button
              @click="limpiarMarcadores"
              class="bg-gray-300 text-black px-4 py-2 rounded-lg w-full hover:bg-gray-400"
            >
              🗑️ Limpiar marcadores
            </button>
          </li>
        </ul>
      </div>
    </transition>

    <!-- Mapa principal -->
    <LMap
      v-if="userPosition"
      :zoom="zoom"
      :center="userPosition"
      style="height: 100vh; width: 100%;"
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
      <LMarker v-for="(evento, index) in eventos" :key="index" :lat-lng="[evento.lat, evento.lng]">
        <LPopup>
          <strong>{{ evento.nombre }}</strong><br />
          {{ evento.descripcion }}
        </LPopup>
      </LMarker>
    </LMap>

    <div v-else class="text-center mt-10 text-gray-600">
      Cargando mapa o esperando permiso de ubicación...
    </div>
  </div>
</template>

<script setup>
import "leaflet/dist/leaflet.css";
import { ref, onMounted } from "vue";
import { LMap, LTileLayer, LMarker, LPopup } from "@vue-leaflet/vue-leaflet";

const userPosition = ref(null);
const eventos = ref([]);
const zoom = ref(13);
const menuOpen = ref(false);

const toggleMenu = () => {
  menuOpen.value = !menuOpen.value;
};

const obtenerUbicacion = () => {
  if (!navigator.geolocation) {
    alert("Tu navegador no soporta geolocalización");
    return;
  }

  navigator.geolocation.getCurrentPosition(
    (pos) => {
      userPosition.value = [pos.coords.latitude, pos.coords.longitude];
    },
    () => {
      alert("No se pudo obtener tu ubicación");
      userPosition.value = [6.25184, -75.56359]; // Medellín por defecto
    }
  );
};

const agregarEvento = (e) => {
  const lat = e.latlng.lat;
  const lng = e.latlng.lng;

  // Verifica si el usuario está autenticado
  const usuario = localStorage.getItem("usuarioActivo");
  if (!usuario) {
    alert("Debes iniciar sesión para crear un evento.");
    return;
  }

  const nombre = prompt("Título del evento:");
  if (!nombre) return;

  const descripcion = prompt("Descripción del evento:");
  eventos.value.push({ nombre, descripcion, lat, lng });
};

const limpiarMarcadores = () => {
  eventos.value = [];
};

const centerOnUser = () => {
  obtenerUbicacion();
};

onMounted(() => {
  obtenerUbicacion();
});
</script>

<style scoped>
.slide-right-enter-active,
.slide-right-leave-active {
  transition: all 0.4s ease;
}
.slide-right-enter-from,
.slide-right-leave-to {
  transform: translateX(100%);
  opacity: 0;
}
</style>
