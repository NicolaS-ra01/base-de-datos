<template>
  <transition name="fade">
    <div v-if="visible" class="fixed inset-0 bg-black bg-opacity-60 z-[1000] flex justify-center items-center" @click.self="close">
      <div class="bg-white p-6 rounded-lg shadow-xl w-full max-w-md">
        <h3 class="text-2xl font-bold mb-4 text-gray-800">{{ title }}</h3>
        <form @submit.prevent="submitForm">
          <input v-model="localEvent.titulo" type="text" placeholder="Título del evento" class="w-full p-2 mb-3 border rounded" required />
          <textarea v-model="localEvent.descripcion" placeholder="Describe el evento..." class="w-full p-2 mb-3 border rounded" required></textarea>
          <input v-model="localEvent.ubicacion" type="text" placeholder="Ubicación (ej: Parque Lleras)" class="w-full p-2 mb-3 border rounded" required />
          <div class="grid grid-cols-2 gap-4">
            <input v-model="localEvent.fecha" type="date" class="w-full p-2 border rounded" required />
            <input v-model="localEvent.hora" type="time" class="w-full p-2 border rounded" />
          </div>
          <div class="flex justify-end mt-5">
            <button type="button" @click="close" class="bg-gray-500 text-white px-4 py-2 rounded mr-2 hover:bg-gray-600">
              Cancelar
            </button>
            <button type="submit" class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
              Guardar Cambios
            </button>
          </div>
        </form>
      </div>
    </div>
  </transition>
</template>

<script setup>
import { ref, watch, defineProps, defineEmits } from 'vue';

const props = defineProps({
  visible: Boolean,
  eventData: Object,
  title: {
    type: String,
    default: 'Editar Evento'
  }
});

const emit = defineEmits(['close', 'save']);

const localEvent = ref({});

watch(() => props.eventData, (newEvent) => {
  if (newEvent) {
    // Creamos una copia para no modificar el original directamente
    localEvent.value = { ...newEvent };
  }
}, { immediate: true, deep: true });

const close = () => {
  emit('close');
};

const submitForm = () => {
  emit('save', localEvent.value);
};
</script>

<style scoped>
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s ease;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
}
</style>