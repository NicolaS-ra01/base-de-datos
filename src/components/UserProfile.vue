<template>
  <div class="container">
    <h2>👤 Mi perfil</h2>
    <p v-if="!user">No hay sesión iniciada.</p>
    <div v-else>
      <p><strong>Correo:</strong> {{ user.email }}</p>
      <h3>Mis eventos</h3>
      <div v-if="myEvents.length">
        <ul>
          <li v-for="(e, i) in myEvents" :key="i">
            <strong>{{ e.title }}</strong> — {{ e.date }} {{ e.time }}<br />
            {{ e.desc }}
          </li>
        </ul>
      </div>
      <p v-else>No has agregado eventos aún.</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const user = ref(JSON.parse(localStorage.getItem('loggedUser')))
const myEvents = ref([])

onMounted(() => {
  const allEvents = JSON.parse(localStorage.getItem('mapEvents')) || []
  if (user.value) {
    myEvents.value = allEvents.filter(e => e.user === user.value.email)
  }
})
</script>
