<template>
  <div class="menu-lateral" :class="{ activo: true }">
    <div class="menu-header">
      <h2>  CulturApp</h2>
      <button class="cerrar" @click="$emit('cerrar-menu')">✕</button>
    </div>
    <ul>
      <li @click="$emit('ir-a', '/')">🏠 Inicio</li>
      <li @click="$emit('ir-a', '/mapa')">🗺️ Ver mapa</li>
      <li @click="$emit('ir-a', '/perfil')">👤 Perfil</li>
      <li @click="$emit('ir-a', '/login')">🔑 Iniciar sesión</li>
      <li @click="$emit('ir-a', '/register')">📝 Registrarse</li>
      <li @click="$emit('ir-a', '/logout')">🚪 Cerrar sesión</li>
    </ul>
  </div>
</template>

<script setup></script>

<style scoped>
.menu-lateral {
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  width: 250px;
  background: #fb923c;
  color: white;
  box-shadow: 2px 0 10px rgba(0, 0, 0, 0.2);
  transform: translateX(0);
  transition: all 0.3s ease;
  padding: 1.5rem;
  z-index: 999;
}

.menu-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.menu-header h2 {
  margin: 0;
}

.cerrar {
  background: none;
  border: none;
  color: white;
  font-size: 1.2rem;
  cursor: pointer;
}

ul {
  list-style: none;
  padding: 0;
  margin-top: 1.5rem;
}

li {
  padding: 0.8rem 0;
  cursor: pointer;
  font-size: 1rem;
  transition: 0.3s;
}

li:hover {
  background: rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  padding-left: 10px;
}
</style>
