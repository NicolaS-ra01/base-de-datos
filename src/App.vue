<template>
  <div id="app" class="app-container">
    <!-- Menú lateral -->
    <transition name="slide">
      <div v-if="mostrarMenu" class="menu-lateral">
        <button @click="navegar('/')">Inicio</button>
        <button @click="navegar('/mapa')">Ver Mapa</button>
        <button @click="navegar('/perfil')">Mi Perfil</button>
        <hr>
        <button @click="logout">Cerrar Sesión</button>
        <button class="cerrar-btn" @click="mostrarMenu = false">×</button>
      </div>
    </transition>
    <div v-if="mostrarMenu" class="menu-overlay" @click="mostrarMenu = false"></div>

    <!-- Botón del menú hamburguesa -->
    <button class="menu-btn" @click="mostrarMenu = true">
      ☰
    </button>

    <!-- Contenido principal -->
    <router-view />
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";

const mostrarMenu = ref(false);
const router = useRouter();

const navegar = (ruta) => {
  mostrarMenu.value = false;
  router.push(ruta);
};

const logout = () => {
  localStorage.removeItem('currentUser');
  mostrarMenu.value = false;
  router.push('/login');
  alert('Has cerrado sesión.');
}
</script>

<style scoped>
.app-container {
  background: #fff7ed;
  min-height: 100vh;
  font-family: "Poppins", sans-serif;
  position: relative;
}

.menu-btn {
  position: fixed;
  top: 1rem;
  left: 1rem;
  background: #f97316;
  color: white;
  border: none;
  border-radius: 10px;
  padding: 0.6rem 0.9rem;
  font-size: 1.2rem;
  cursor: pointer;
  z-index: 1000;
  transition: all 0.3s ease;
}

.menu-btn:hover {
  background: #ea580c;
  transform: scale(1.05);
}

.menu-lateral {
  position: fixed;
  top: 0;
  left: 0;
  height: 100%;
  width: 250px;
  background: #fffaf3;
  box-shadow: 2px 0 10px rgba(0,0,0,0.2);
  z-index: 1001;
  padding: 4rem 1rem 1rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.menu-lateral button {
  background: none;
  border: none;
  text-align: left;
  font-size: 1.2rem;
  color: #4b2e05;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 8px;
}
.menu-lateral button:hover { background: #fde6d0; }
.menu-lateral hr { border-color: #d6b894; margin: 1rem 0; }
.cerrar-btn { position: absolute; top: 1rem; right: 1rem; font-size: 2rem; }
.menu-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.4); z-index: 1000; }

.slide-enter-active, .slide-leave-active {
  transition: transform 0.3s ease;
}
.slide-enter-from, .slide-leave-to {
  transform: translateX(-100%);
}
</style>
