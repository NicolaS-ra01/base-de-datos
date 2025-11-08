<template>
  <div class="home-view">
    <header class="header">
      <h1 class="title">Bienvenido a CulturApp</h1>
      <p class="subtitle">Tu guía de eventos culturales en la ciudad.</p>
      <div class="actions">
        <button @click="goToMap" class="action-btn">🗺️ Ir al Mapa</button>
        <button @click="goToProfile" class="action-btn">👤 Ver mi Perfil</button>
      </div>
    </header>

    <section class="event-list">
      <h2 class="section-title">Próximos Eventos</h2>
      <div v-if="eventos.length > 0" class="table-container">
        <table class="event-table">
          <thead>
            <tr>
              <th>Nombre del Evento</th>
              <th>Descripción Corta</th>
              <th>Fecha</th>
              <th>Hora</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="evento in eventos" :key="evento.id">
              <td>{{ evento.titulo }}</td>
              <td>{{ evento.descripcion_corta }}</td>
              <td>{{ evento.fecha }}</td>
              <td>{{ evento.hora }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div v-else class="no-events">
        <p>No hay eventos próximos en este momento. ¡Sé el primero en agregar uno desde el mapa!</p>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { api } from "../api";

const router = useRouter();
const eventos = ref([]);

// Navegación
function goToMap() {
  router.push("/mapa");
}

function goToProfile() {
  router.push("/perfil");
}

// Cargar eventos desde la API
onMounted(() => {
  cargarEventos();
});

async function cargarEventos() {
  try {
    const response = await api.get("/api/events"); // Corregido para que coincida con el endpoint
    eventos.value = response.data;
  } catch (err) {
    console.error("Error al cargar los eventos:", err);
  }
}
</script>

<style scoped>
.home-view { padding: 2rem; text-align: center; }
.header { margin-bottom: 3rem; }
.title { font-size: 2.5rem; font-weight: bold; color: #f97316; }
.subtitle { font-size: 1.2rem; color: #4b2e05; }
.actions { margin-top: 1.5rem; display: flex; justify-content: center; gap: 1rem; }
.action-btn { background: #f97316; color: white; border: none; padding: 0.8rem 1.5rem; border-radius: 8px; cursor: pointer; font-weight: 600; transition: background 0.3s; }
.action-btn:hover { background: #ea580c; }
.section-title { font-size: 2rem; font-weight: bold; color: #4b2e05; margin-bottom: 1.5rem; }
.table-container { background: #fffaf3; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); overflow: hidden; }
.event-table { width: 100%; border-collapse: collapse; }
.event-table th, .event-table td { padding: 1rem; text-align: left; border-bottom: 1px solid #fde6d0; }
.event-table th { background: #fde6d0; color: #4b2e05; }
.event-table tr:last-child td { border-bottom: none; }
.event-table tr:hover { background: #fff0e1; }
.no-events { margin-top: 2rem; color: #718096; }
</style>
