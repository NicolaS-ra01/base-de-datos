<template>
  <div class="auth-container">
    <h2>Iniciar Sesión</h2>
    <form @submit.prevent="loginUser">
      <input v-model="email" type="email" placeholder="Correo" required />
      <input v-model="password" type="password" placeholder="Contraseña" required />
      <button type="submit">Entrar</button>
    </form>
    <p>¿No tienes cuenta? 
      <router-link to="/register" class="register-link">Regístrate</router-link>
    </p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const email = ref('')
const password = ref('')
const router = useRouter()

function loginUser() {
  const users = JSON.parse(localStorage.getItem('users')) || []
  const user = users.find(u => u.email === email.value && u.password === password.value)

  if (user) {
    localStorage.setItem('loggedUser', JSON.stringify(user))
    alert('Inicio de sesión exitoso 🎉')
    router.push('/')
  } else {
    alert('Credenciales incorrectas')
  }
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
.register-link {
  color: #ea580c;
  font-weight: 600;
}
</style>
