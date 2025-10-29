<template>
  <div class="home">
    <!-- Sección principal -->
    <section class="hero">
      <h1>🌆 Bienvenido a CulturApp</h1>
      <p>Explora, comparte y descubre eventos culturales en Medellín.</p>
      <button @click="goToMap">Ver mapa de eventos</button>
    </section>

    <!-- Sección de acciones -->
    <section class="actions">
      <h2>¿Qué deseas hacer?</h2>
      <button @click="goToProfile">Ver mi perfil</button>
    </section>

    <!-- Sección de próximos eventos -->
    <section class="eventos">
      <h2>📅 Próximos Eventos</h2>

      <table v-if="eventos.length > 0" class="event-table">
        <thead>
          <tr>
            <th>Nombre</th>
            <th>Descripción</th>
            <th>Fecha inicio</th>
            <th>Hora</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(event, index) in eventos" :key="index">
            <td>{{ event.titulo }}</td>
            <td>{{ event.descripcion }}</td>
            <td>{{ event.fecha_inicio }}</td>
            <td>{{ event.hora || '—' }}</td>
          </tr>
        </tbody>
      </table>

      <p v-else>No hay eventos registrados aún.</p>
    </section>
  </div>
</template>

<script setup>
import { useRouter } from "vue-router";
import { ref, onMounted } from "vue";
import { api } from "../api"; // Tu instancia Axios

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
    const response = await api.get("/events/");
    eventos.value = response.data;
  } catch (err) {
    console.error(err);
  }
}

</script>

<style scoped>
.hero {
  text-align: center;
  padding: 3rem;
  background: linear-gradient(to right, #f97316, #fb923c);
  color: white;
  border-radius: 12px;
  margin-bottom: 2rem;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.2);
}

.actions {
  text-align: center;
  margin-bottom: 2rem;
}

button {
  margin: 10px;
  background: #f97316;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 8px;
  cursor: pointer;
  transition: 0.3s;
}

button:hover {
  background: #fb923c;
}

/* Sección de eventos */
.eventos {
  margin: 2rem auto;
  width: 90%;
  max-width: 800px;
  background: #fff;
  border-radius: 12px;
  padding: 1.5rem 2rem;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  text-align: center;
}

.eventos h2 {
  color: #d66b1a;
  margin-bottom: 1rem;
}

.event-table {
  margin: 0 auto;
  border-collapse: collapse;
  width: 100%;
  background: #fff8f2;
  border-radius: 12px;
  overflow: hidden;
}

.event-table th,
.event-table td {
  padding: 0.75rem;
  border-bottom: 1px solid #e5b17f;
}

.event-table th {
  background: #d66b1a;
  color: white;
  text-transform: uppercase;
}

.event-table tr:hover {
  background: #ffe4c4;
}
</style>
