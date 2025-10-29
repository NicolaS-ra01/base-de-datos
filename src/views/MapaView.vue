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
        <input v-model="form.titulo" type="text" placeholder="Ej: Feria del Libro" />

        <label>Descripción:</label>
        <textarea v-model="form.descripcion" placeholder="Describe el evento..."></textarea>

        <label>Fecha:</label>
        <input v-model="form.fecha_inicio" type="date" />

        <label>Hora:</label>
        <input v-model="form.hora" type="time" />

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
import { api } from "../api"; // Axios configurado con baseURL

export default {
  name: "MapaView",
  data() {
    return {
      map: null,
      markers: [],
      showForm: false,
      form: {
        titulo: "",
        descripcion: "",
        fecha_inicio: "",
        hora: "",
        lat: null,
        lng: null,
      },
    };
  },
  mounted() {
    this.map = L.map("map").setView([6.2442, -75.5812], 13);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: "&copy; OpenStreetMap contributors",
    }).addTo(this.map);

    this.cargarEventos(); // cargar eventos desde API

    this.map.on("click", (e) => {
      this.form.lat = e.latlng.lat;
      this.form.lng = e.latlng.lng;
      this.showForm = true;
    });
  },
  methods: {
    async saveEvent() {
      const { titulo, descripcion, fecha_inicio, hora, lat, lng } = this.form;
      if (!titulo || !descripcion || !fecha_inicio) {
        alert("Por favor completa todos los campos.");
        return;
      }

      try {
        const response = await api.post("/events/", {
          titulo,
          descripcion,
          fecha_inicio,
          hora,
          ubicacion: `Lat:${lat}, Lng:${lng}`,
        });

        const nuevoEvento = response.data;

        L.marker([lat, lng])
          .addTo(this.map)
          .bindPopup(
            `<b>${nuevoEvento.titulo}</b><br>${nuevoEvento.descripcion}<br>${nuevoEvento.fecha_inicio} ${nuevoEvento.hora || ''}`
          );

        this.markers.push(nuevoEvento);
        this.showForm = false;
        this.form = { titulo: "", descripcion: "", fecha_inicio: "", hora: "", lat: null, lng: null };

        alert("✅ Evento agregado correctamente.");
      } catch (err) {
        console.error(err);
        alert("Error al guardar el evento.");
      }
    },
    cancelEvent() {
      this.showForm = false;
      this.form = { titulo: "", descripcion: "", fecha_inicio: "", hora: "", lat: null, lng: null };
    },
    async cargarEventos() {
      try {
        const response = await api.get("/events/");
        const eventos = response.data;

        eventos.forEach((e) => {
          let lat = 6.2442, lng = -75.5812;
          if (e.ubicacion?.includes("Lat") && e.ubicacion?.includes("Lng")) {
            const match = e.ubicacion.match(/Lat:\s*([0-9.-]+),\s*Lng:\s*([0-9.-]+)/);
            if (match) {
              lat = parseFloat(match[1]);
              lng = parseFloat(match[2]);
            }
          }

          L.marker([lat, lng])
            .addTo(this.map)
            .bindPopup(`<b>${e.titulo}</b><br>${e.descripcion}<br>${e.fecha_inicio} ${e.hora || ''}`);

          this.markers.push(e);
        });
      } catch (err) {
        console.error("Error al cargar eventos:", err);
      }
    },
  },
};
</script>

<style scoped>
/* Mantener estilos de tu versión anterior */
.mapa-view { text-align: center; padding: 1.5rem; color: #4b2e05; }
#map { width: 90%; height: 450px; margin: 1rem auto; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.2); z-index: 0; }
.form-overlay { position: fixed; top:0; left:0; width:100%; height:100%; background: rgba(0,0,0,0.5); display:flex; align-items:center; justify-content:center; z-index:999; }
.form-card { background:#fffaf3; padding:1.5rem; border-radius:12px; box-shadow:0 4px 12px rgba(0,0,0,0.3); width:320px; text-align:left; color:#4b2e05; }
.form-card h3 { text-align:center; margin-bottom:1rem; color:#d66b1a; }
.form-card label { font-weight:bold; display:block; margin-top:0.5rem; }
.form-card input, .form-card textarea { width:100%; padding:0.4rem; border-radius:6px; border:1px solid #d6b894; margin-top:0.25rem; }
.buttons { display:flex; justify-content:space-between; margin-top:1rem; }
button { background:#d66b1a; border:none; color:white; padding:0.5rem 1rem; border-radius:8px; cursor:pointer; }
button.cancel { background:#888; }
</style>
