<template>
  <nav class="navbar">
    <h2 class="logo">CulturApp</h2>
    <div class="links">
      <router-link to="/">Inicio</router-link>
      <router-link to="/mapa">Mapa</router-link>
      <router-link v-if="!user" to="/login">Iniciar Sesión</router-link>
      <router-link v-if="!user" to="/register">Registrarse</router-link>
      <button v-if="user" @click="logout" class="logout-btn">Cerrar Sesión</button>
    </div>
  </nav>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const user = ref(null)

onMounted(() => {
  user.value = JSON.parse(localStorage.getItem('loggedUser'))
})

function logout() {
  localStorage.removeItem('loggedUser')
  location.reload()
}
</script>

<style scoped>
.navbar {
  background: #374151;
  color: white;
  display: flex;
  justify-content: space-between;
  padding: 1rem 2rem;
  align-items: center;
}
.links {
  display: flex;
  gap: 1rem;
  align-items: center;
}
a {
  color: white;
  text-decoration: none;
}
.logout-btn {
  background: #ef4444;
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 6px;
  cursor: pointer;
}
.logout-btn:hover {
  background: #dc2626;
}
</style>
