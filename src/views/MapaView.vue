<template>
  <div class="mapa-view">
    <h1>Mapa Cultural</h1>
    <p>Haz clic en el mapa para agregar un evento cultural.</p>

    <div id="map"></div>

    <!-- Formulario emergente -->
    <div v-if="showForm" class="form-overlay">
      <div class="form-card">
        <h3>Agregar nuevo evento</h3>
        <label>Nombre del evento:</label>
        <input v-model="form.title" type="text" placeholder="Ej: Feria del Libro" />

        <label>Descripción:</label>
        <textarea v-model="form.description" placeholder="Describe el evento..."></textarea>

        <label>Fecha:</label>
        <input v-model="form.date" type="date" />

        <label>Hora:</label>
        <input v-model="form.time" type="time" />

        <div class="buttons">
          <button @click="saveEvent">Guardar</button>
          <button @click="cancelEvent" class="cancel">Cancelar</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import L from "leaflet";
import "leaflet/dist/leaflet.css";

export default {
  name: "MapaView",
  data() {
    return {
      map: null,
      markers: [],
      showForm: false,
      form: {
        title: "",
        description: "",
        date: "",
        time: "",
        lat: null,
        lng: null,
      },
    };
  },
  mounted() {
    // Crear mapa
    this.map = L.map("map").setView([6.2442, -75.5812], 13);

    // Capa base
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: "&copy; OpenStreetMap contributors",
    }).addTo(this.map);

    // Cargar marcadores previos
    this.loadMarkers();

    // Detectar clics en el mapa
    this.map.on("click", (e) => {
      this.form.lat = e.latlng.lat;
      this.form.lng = e.latlng.lng;
      this.showForm = true;
    });
  },
  methods: {
    saveEvent() {
      const { title, description, date, time, lat, lng } = this.form;
      if (!title || !description || !date || !time) {
        alert("Por favor completa todos los campos.");
        return;
      }

      const newMarker = {
        title,
        description,
        date,
        time,
        lat,
        lng,
      };

      // Crear marcador en el mapa
      L.marker([lat, lng])
        .addTo(this.map)
        .bindPopup(`<b>${title}</b><br>${description}<br>${date} ${time}`);

      // Guardar en localStorage
      this.markers.push(newMarker);
      localStorage.setItem("eventMarkers", JSON.stringify(this.markers));

      this.showForm = false;
      this.form = { title: "", description: "", date: "", time: "", lat: null, lng: null };
      alert("✅ Evento agregado correctamente. Aparecerá en el inicio al recargar.");
    },
    cancelEvent() {
      this.showForm = false;
      this.form = { title: "", description: "", date: "", time: "", lat: null, lng: null };
    },
    loadMarkers() {
      const saved = JSON.parse(localStorage.getItem("eventMarkers")) || [];
      saved.forEach((m) => {
        L.marker([m.lat, m.lng])
          .addTo(this.map)
          .bindPopup(`<b>${m.title}</b><br>${m.description}<br>${m.date} ${m.time}`);
        this.markers.push(m);
      });
    },
  },
};
</script>

<style scoped>
.mapa-view {
  text-align: center;
  padding: 1.5rem;
  color: #4b2e05;
}

#map {
  width: 90%;
  height: 450px;
  margin: 1rem auto;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  z-index: 0;
}

/* Formulario emergente */
.form-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
}

.form-card {
  background: #fffaf3;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  width: 320px;
  text-align: left;
  color: #4b2e05;
}

.form-card h3 {
  text-align: center;
  margin-bottom: 1rem;
  color: #d66b1a;
}

.form-card label {
  font-weight: bold;
  display: block;
  margin-top: 0.5rem;
}

.form-card input,
.form-card textarea {
  width: 100%;
  padding: 0.4rem;
  border-radius: 6px;
  border: 1px solid #d6b894;
  margin-top: 0.25rem;
}

.buttons {
  display: flex;
  justify-content: space-between;
  margin-top: 1rem;
}

button {
  background: #d66b1a;
  border: none;
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  cursor: pointer;
}

button.cancel {
  background: #888;
}
</style>
