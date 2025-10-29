<template>
  <div class="perfil-view bg-orange-50 min-h-screen flex flex-col items-center justify-center text-center p-6">
    <h1 class="text-3xl font-bold text-orange-600 mb-6">Mi Perfil</h1>

    <div v-if="usuario" class="bg-white rounded-2xl shadow-lg p-6 w-full max-w-md">
      <img
        src="https://cdn-icons-png.flaticon.com/512/149/149071.png"
        alt="Avatar"
        class="w-24 h-24 mx-auto rounded-full mb-4 border-4 border-orange-400"
      />
      <h2 class="text-2xl font-semibold text-gray-800 mb-2">{{ usuario.nombre }}</h2>
      <p class="text-gray-600 mb-1"><strong>Email:</strong> {{ usuario.email }}</p>
      <p class="text-gray-600 mb-4"><strong>Registrado desde:</strong> {{ usuario.fechaRegistro }}</p>

      <button
        @click="cerrarSesion"
        class="mt-4 bg-orange-500 hover:bg-orange-600 text-white font-semibold px-6 py-2 rounded-full shadow-md transition"
      >
        Cerrar Sesión
      </button>
    </div>

    <div v-else class="text-gray-700 bg-white p-6 rounded-2xl shadow-md">
      <p class="mb-4">No has iniciado sesión aún.</p>
      <router-link
        to="/login"
        class="bg-orange-500 hover:bg-orange-600 text-white font-semibold px-6 py-2 rounded-full shadow-md transition"
      >
        Iniciar Sesión
      </router-link>
    </div>
  </div>
</template>

<script>
export default {
  name: "PerfilView",
  data() {
    return {
      usuario: null
    };
  },
  mounted() {
    this.cargarUsuario();
  },
  methods: {
    async cargarUsuario() {
      try {
        const token = localStorage.getItem("token");
        const response = await api.get("/users/me", {
          headers: { Authorization: `Bearer ${token}` }
        });
        this.usuario = response.data;
      } catch (err) {
        console.error(err);
        this.usuario = null;
      }
    },
    cerrarSesion() {
      localStorage.removeItem("token");
      this.usuario = null;
      this.$router.push("/login");
    }
  }
};
</script>

<style scoped>
.perfil-view {
  background: linear-gradient(180deg, #fffaf5, #ffe8cc);
}
</style>
