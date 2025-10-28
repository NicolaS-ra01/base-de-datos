<template>
  <div class="register-container">
    <h1>Registro</h1>

    <form @submit.prevent="register">
      <input v-model="nombre" type="text" placeholder="Nombre completo" required />
      <input v-model="email" type="email" placeholder="Correo electrónico" required />
      <input v-model="password" type="password" placeholder="Contraseña" required />

      <button type="submit">Registrar</button>

      <p class="link">
        ¿Ya tienes cuenta?
        <router-link to="/login">Inicia sesión</router-link>
      </p>
    </form>

    <p v-if="mensaje" class="mensaje">{{ mensaje }}</p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();
const nombre = ref("");
const email = ref("");
const password = ref("");
const mensaje = ref("");

const register = () => {
  const usuarios = JSON.parse(localStorage.getItem("usuarios")) || [];
  const existe = usuarios.find(u => u.email === email.value);

  if (existe) {
    mensaje.value = "⚠️ El usuario ya está registrado.";
    return;
  }

  const nuevoUsuario = {
    nombre: nombre.value,
    email: email.value,
    password: password.value,
    fechaRegistro: new Date().toLocaleString()
  };

  usuarios.push(nuevoUsuario);
  localStorage.setItem("usuarios", JSON.stringify(usuarios));
  mensaje.value = "✅ Registro exitoso.";
  setTimeout(() => router.push("/login"), 1200);
};
</script>

<style scoped>
.register-container {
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

.mensaje {
  margin-top: 1rem;
  color: green;
}
</style>
