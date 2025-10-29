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

    <p v-if="mensaje" :class="mensajeClase">{{ mensaje }}</p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { api } from "../api"; // Axios configurado con baseURL

const router = useRouter();
const nombre = ref("");
const email = ref("");
const password = ref("");
const mensaje = ref("");
const mensajeClase = ref("mensaje"); // clase CSS para mostrar mensaje

const register = async () => {
  try {
    const response = await api.post("/auth/register", {
      nombre: nombre.value,
      email: email.value,
      password: password.value
    });

    mensaje.value = "✅ Registro exitoso. Redirigiendo al login...";
    mensajeClase.value = "mensaje-exito";

    // Limpiar formulario
    nombre.value = "";
    email.value = "";
    password.value = "";

    setTimeout(() => router.push("/login"), 1200);
  } catch (err) {
    console.error(err);
    mensaje.value = err.response?.data?.message || "⚠️ Error al registrar el usuario.";
    mensajeClase.value = "mensaje-error";
  }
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

.mensaje-exito {
  margin-top: 1rem;
  color: green;
  font-weight: bold;
}

.mensaje-error {
  margin-top: 1rem;
  color: red;
  font-weight: bold;
}
</style>
