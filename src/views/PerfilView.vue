<template>
  <div class="profile-container">
    <!-- Modal de Edición -->
    <EventFormModal
      :visible="isEditModalVisible"
      :event-data="selectedEvent"
      @close="closeEditModal"
      @save="saveEvent"
    />

    <div v-if="user" class="profile-header">
      <h1 class="text-4xl font-bold text-gray-800">Hola, {{ user.nombre }}</h1>
      <p class="text-lg text-gray-600">{{ user.email }}</p>
    </div>
    <div v-else>
      <p>Cargando perfil...</p>
    </div>

    <div class="user-events">
      <h2 class="text-2xl font-semibold mb-4">Mis Eventos Creados</h2>
      <div v-if="events.length > 0">
        <table class="event-table">
          <thead>
            <tr>
              <th>Título</th>
              <th>Fecha</th>
              <th>Ubicación</th>
              <th>Estado</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="event in events" :key="event.id">
              <td>{{ event.titulo }}</td>
              <td>{{ event.fecha }}</td>
              <td>{{ event.ubicacion }}</td>
              <td>
                <span :class="['status-badge', getStatusClass(event.estado)]">
                  {{ event.estado }}
                </span>
              </td>
              <td>
                <button @click="openEditModal(event)" class="action-button edit-button">
                  Editar
                </button>
                <button @click="deleteEvent(event.id)" class="action-button delete-button">
                  Eliminar
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <div v-else class="no-events">
        <p>Aún no has creado ningún evento. ¡Anímate a crear uno desde el mapa!</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { api } from '../api';
import { useRouter } from 'vue-router';
import EventFormModal from '../components/EventFormModal.vue'; // Importamos el modal

const user = ref(null);
const events = ref([]);
const router = useRouter();

const isEditModalVisible = ref(false);
const selectedEvent = ref(null);

onMounted(() => {
  const currentUser = localStorage.getItem('currentUser');
  if (!currentUser) {
    // Si no hay usuario, redirigir al login
    router.push('/login');
    return;
  }
  user.value = JSON.parse(currentUser);
  loadUserEvents();
});

async function loadUserEvents() {
  if (!user.value || !user.value.id) return;

  try {
    const response = await api.get(`/api/users/${user.value.id}/events`);
    events.value = response.data;
  } catch (error) {
    console.error("Error al cargar los eventos del usuario:", error);
    alert("No se pudieron cargar tus eventos.");
  }
}

function openEditModal(event) {
  // Hacemos una copia para evitar la reactividad no deseada
  selectedEvent.value = { ...event, fecha: event.fecha.split('T')[0] }; // Formateamos la fecha para el input
  isEditModalVisible.value = true;
}

function closeEditModal() {
  isEditModalVisible.value = false;
  selectedEvent.value = null;
}

async function saveEvent(updatedEvent) {
  try {
    const response = await api.put(`/api/events/${updatedEvent.id}`, {
      ...updatedEvent,
      user_id: user.value.id
    });

    // Actualizamos el evento en la lista local
    const index = events.value.findIndex(e => e.id === updatedEvent.id);
    if (index !== -1) {
      events.value[index] = response.data;
    }

    alert("Evento actualizado correctamente.");
    closeEditModal();
  } catch (error) {
    console.error("Error al actualizar el evento:", error);
    alert(error.response?.data?.detail || "No se pudo actualizar el evento.");
  }
}

async function deleteEvent(eventId) {
  if (!confirm("¿Estás seguro de que quieres eliminar este evento? Esta acción no se puede deshacer.")) {
    return;
  }

  try {
    // El endpoint requiere el ID del usuario que realiza la acción para la auditoría
    await api.delete(`/api/events/${eventId}`, {
      data: { user_id: user.value.id } 
    });

    // Elimina el evento de la lista local para que la UI se actualice al instante
    events.value = events.value.filter(event => event.id !== eventId);
    alert("Evento eliminado correctamente.");
  } catch (error) {
    console.error("Error al eliminar el evento:", error);
    alert(error.response?.data?.detail || "No se pudo eliminar el evento.");
  }
}

function getStatusClass(status) {
  if (status === 'PUBLICADO') return 'status-published';
  if (status === 'PENDIENTE') return 'status-pending';
  if (status === 'INACTIVO') return 'status-inactive';
  return '';
}
</script>

<style scoped>
.profile-container {
  padding: 2rem;
  max-width: 900px;
  margin: 0 auto;
}
.profile-header {
  text-align: center;
  margin-bottom: 3rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid #e2e8f0;
}
.user-events {
  background-color: #fff;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}
.no-events {
  text-align: center;
  padding: 2rem;
  color: #718096;
}
.status-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-weight: 600;
  font-size: 0.8rem;
}
.status-published { background-color: #c6f6d5; color: #2f855a; }
.status-pending { background-color: #feebc8; color: #975a16; }
.status-inactive { background-color: #fed7d7; color: #9b2c2c; }
/* Reutilizamos estilos de HomeView para la tabla */
.event-table { margin: 0 auto; border-collapse: collapse; width: 100%; }
.event-table th, .event-table td { padding: 0.75rem; border-bottom: 1px solid #e2e8f0; }
.event-table td:last-child { text-align: center; display: flex; gap: 0.5rem; justify-content: center; }
.event-table th { background: #f7fafc; color: #4a5568; text-transform: uppercase; font-size: 0.8rem; }
.event-table tr:hover { background: #f7fafc; }

.action-button {
  border: none;
  padding: 0.4rem 0.8rem;
  border-radius: 6px;
  color: white;
  cursor: pointer;
  font-size: 0.8rem;
  font-weight: 600;
}
.edit-button { background-color: #3b82f6; }
.edit-button:hover { background-color: #2563eb; }
.delete-button { background-color: #ef4444; }
.delete-button:hover { background-color: #dc2626; }
</style>
