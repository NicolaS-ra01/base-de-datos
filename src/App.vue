<template>
  <div id="app" class="app-container">
    <!-- Menú lateral -->
    <MenuLateral
      v-if="mostrarMenu"
      @cerrar-menu="mostrarMenu = false"
      @ir-a="navegar"
    />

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
import MenuLateral from "./components/MenuLateral.vue";

const mostrarMenu = ref(false);
const router = useRouter();

const navegar = (ruta) => {
  mostrarMenu.value = false;
  router.push(ruta);
};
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
</style>
