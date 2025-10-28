<template>
  <div class="login-container">
    <h1>Iniciar Sesión</h1>

    <form @submit.prevent="login">
      <input v-model="email" type="email" placeholder="Correo electrónico" required />
      <input v-model="password" type="password" placeholder="Contraseña" required />

      <button type="submit">Entrar</button>

      <p class="link">
        ¿No tienes cuenta?
        <router-link to="/register">Regístrate aquí</router-link>
      </p>
    </form>

    <p v-if="error" class="error">{{ error }}</p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();
const email = ref("");
const password = ref("");
const error = ref("");

const login = () => {
  const usuarios = JSON.parse(localStorage.getItem("usuarios")) || [];
  const user = usuarios.find(u => u.email === email.value && u.password === password.value);

  if (user) {
    localStorage.setItem("usuarioActual", JSON.stringify(user));
    router.push("/");
  } else {
    error.value = "Correo o contraseña incorrectos";
  }
};
</script>

<style scoped>
.login-container {
  max-width: 400px;
  margin: 100px auto;
  padding: 2rem;
  background: #fff7ed;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
  text-align: center;
}

h1 {
  color: #ea580c;
  margin-bottom: 1.5rem;
}

input {
  display: block;
  width: 100%;
  margin-bottom: 1rem;
  padding: 0.8rem;
  border: 1px solid #f97316;
  border-radius: 8px;
  outline: none;
}

button {
  width: 100%;
  background: #f97316;
  color: white;
  padding: 0.8rem;
  border: none;
  border-radius: 8px;
  font-weight: bold;
  cursor: pointer;
  transition: 0.3s;
}

button:hover {
  background: #ea580c;
}

.link {
  margin-top: 1rem;
}

.link a {
  color: #f97316;
  text-decoration: none;
  font-weight: bold;
}

.error {
  color: red;
  margin-top: 10px;
}
</style>
