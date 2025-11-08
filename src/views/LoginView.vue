<template>
  <div class="auth-container">
    <h2>Iniciar Sesión</h2>
    <form @submit.prevent="login">
      <input v-model="email" type="email" placeholder="Correo" required />
      <input v-model="password" type="password" placeholder="Contraseña" required />
      <button type="submit">Iniciar Sesión</button>
    </form>
    <p v-if="error" class="error-message">{{ error }}</p>
    <p>¿No tienes cuenta? <router-link to="/register">Regístrate</router-link></p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api'

const email = ref('')
const password = ref('')
const error = ref('') // Para mostrar mensajes de error en el template
const router = useRouter()

async function login() {
  error.value = '' // Limpiamos errores previos
  try {
    const response = await api.post('/api/login', {
      email: email.value,
      password: password.value,
    });

    // El backend devuelve el objeto del usuario, lo guardamos en localStorage
    localStorage.setItem('currentUser', JSON.stringify(response.data));
    
    alert('Inicio de sesión exitoso ✅');
    router.push('/'); // Redirigimos al home

  } catch (err) {
    console.error("Error en el inicio de sesión:", err);
    // Usamos el mensaje de error que nos envía la API de FastAPI
    error.value = err.response?.data?.detail || 'Ocurrió un error inesperado.';
    alert(error.value); // También mostramos una alerta para el usuario
  }
}
</script>

<style scoped>
/* Usando los estilos del RegisterView para consistencia */
.auth-container {
  background: #fffaf3;
  padding: 2rem;
  border-radius: 12px;
  width: 300px;
  margin: 60px auto;
  text-align: center;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  color: #4b2e05;
}
input {
  width: 100%;
  margin: 8px 0;
  padding: 10px;
  border: 1px solid #e5b17f;
  border-radius: 8px;
}
button {
  background: #f97316;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 8px;
  cursor: pointer;
  margin-top: 10px;
}
button:hover {
  background: #ea580c;
}
.error-message {
  color: #ef4444;
  margin-top: 1rem;
}
a {
  color: #f97316;
  font-weight: 600;
}
</style>