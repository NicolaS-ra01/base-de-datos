<template>
  <div class="auth-container">
    <h2>Registrarse</h2>
    <form @submit.prevent="registerUser">
      <input v-model="name" type="text" placeholder="Nombre" required />
      <input v-model="email" type="email" placeholder="Correo" required />
      <input v-model="password" type="password" placeholder="Contraseña" required />
      <button type="submit">Registrar</button>
    </form>
    <p>¿Ya tienes cuenta? <router-link to="/login">Inicia sesión</router-link></p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const name = ref('')
const email = ref('')
const password = ref('')
const router = useRouter()

function registerUser() {
  const users = JSON.parse(localStorage.getItem('users')) || []
  if (users.some(u => u.email === email.value)) {
    alert('Ese correo ya está registrado')
    return
  }

  users.push({ name: name.value, email: email.value, password: password.value })
  localStorage.setItem('users', JSON.stringify(users))
  alert('Usuario registrado con éxito ✅')
  router.push('/login')
}
</script>

<style scoped>
.auth-container {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  width: 300px;
  margin: 60px auto;
  text-align: center;
  box-shadow: 0 3px 10px rgba(0,0,0,0.1);
}
input {
  width: 100%;
  margin: 8px 0;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 8px;
}
button {
  background: #10b981;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 8px;
  cursor: pointer;
  margin-top: 10px;
}
button:hover {
  background: #059669;
}
</style>
