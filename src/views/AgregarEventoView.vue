<template>
  <div class="agregar-evento-view bg-orange-50 min-h-screen flex flex-col items-center justify-center p-6">
    <h1 class="text-3xl font-bold text-orange-600 mb-6">Agregar Evento Manualmente</h1>

    <form
      @submit.prevent="crearEvento"
      class="bg-white shadow-lg rounded-2xl p-6 w-full max-w-md space-y-4"
    >
      <div>
        <label class="block text-gray-700 font-semibold mb-2">Título del evento</label>
        <input
          v-model="nuevoEvento.titulo"
          type="text"
          required
          class="w-full border border-orange-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-orange-400"
          placeholder="Ejemplo: Feria cultural"
        />
      </div>

      <div>
        <label class="block text-gray-700 font-semibold mb-2">Descripción</label>
        <textarea
          v-model="nuevoEvento.descripcion"
          required
          class="w-full border border-orange-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-orange-400"
          placeholder="Describe brevemente el evento..."
        ></textarea>
      </div>

      <div>
        <label class="block text-gray-700 font-semibold mb-2">Fecha de inicio</label>
        <input
          v-model="nuevoEvento.fecha_inicio"
          type="date"
          required
          class="w-full border border-orange-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-orange-400"
        />
      </div>

      <div>
        <label class="block text-gray-700 font-semibold mb-2">Fecha de fin</label>
        <input
          v-model="nuevoEvento.fecha_fin"
          type="date"
          required
          class="w-full border border-orange-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-orange-400"
        />
      </div>

      <div>
        <label class="block text-gray-700 font-semibold mb-2">Ubicación</label>
        <input
          v-model="nuevoEvento.ubicacion"
          type="text"
          required
          class="w-full border border-orange-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-orange-400"
          placeholder="Ejemplo: Parque de los Deseos"
        />
      </div>

      <button
        type="submit"
        class="bg-orange-500 hover:bg-orange-600 text-white font-semibold w-full py-2 rounded-lg shadow-md transition"
      >
        Guardar Evento
      </button>
    </form>

    <router-link
      to="/"
      class="mt-6 text-orange-600 hover:text-orange-700 font-semibold"
    >
      ← Volver al inicio
    </router-link>
  </div>
</template>

<script>
import { api } from "../api";

export default {
  name: "AgregarEventoView",
  data() {
    return {
      nuevoEvento: {
        titulo: "",
        descripcion: "",
        fecha_inicio: "",
        fecha_fin: "",
        ubicacion: "",
      },
    };
  },
  methods: {
    async crearEvento() {
      try {
        const response = await api.post("/events/", this.nuevoEvento);
        alert(`Evento "${response.data.titulo}" creado correctamente.`);
        // Limpiar formulario
        this.nuevoEvento = { titulo: "", descripcion: "", fecha_inicio: "", fecha_fin: "", ubicacion: "" };
      } catch (err) {
        console.error(err);
        alert("Error al crear el evento.");
      }
    },
  },
};
</script>

<style scoped>
.agregar-evento-view {
  background: linear-gradient(180deg, #fffaf5, #ffe8cc);
}
</style>
