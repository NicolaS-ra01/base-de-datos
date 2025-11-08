<template>
  <div class="auth-container">
    <h2>Registrarse</h2>
    <form @submit.prevent="registerUser">
      <input v-model="name" type="text" placeholder="Nombre" required />
      <input v-model="email" type="email" placeholder="Correo" required />
      <input v-model="password" type="password" placeholder="Contraseña" required />
      <button type="submit">Registrar</button>
    </form>
    <p v-if="errorMessage" class="error-message">{{ errorMessage }}</p>
    <p>¿Ya tienes cuenta? <router-link to="/login">Inicia sesión</router-link></p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api'

const name = ref('')
const email = ref('')
const password = ref('')
const errorMessage = ref('')
const router = useRouter()

async function registerUser() {
  try {
    const response = await api.post('/api/register', {
      name: name.value,
      email: email.value,
      password: password.value, // En una app real, el frontend nunca debería enviar la contraseña en texto plano. HTTPS es obligatorio.
    });

    alert(response.data.message || 'Usuario registrado con éxito ✅');
    router.push('/login');
  } catch (error) {
    console.error("Error en el registro:", error.response?.data || error.message);
    errorMessage.value = error.response?.data?.detail || 'Ocurrió un error al registrar el usuario.';
    // No usamos alert para una mejor UX
  }
}
</script>

<style scoped>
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
.error-message {
  color: #ef4444;
  margin-top: 1rem;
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
a {
  color: #f97316;
  font-weight: 600;
}
</style>
