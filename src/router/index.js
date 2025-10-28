import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import MapView from '../components/MapView.vue'
import MapaView from '../views/MapaView.vue'
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import PerfilView from '../views/PerfilView.vue'
import AgregarEventoView from '../views/AgregarEventoView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/mapa', name: 'mapa', component: MapaView },
    { path: '/mapview', name: 'mapview', component: MapView },
    { path: '/login', name: 'login', component: LoginView },
    { path: '/register', name: 'register', component: RegisterView },
    { path: '/perfil', name: 'perfil', component: PerfilView },
    { path: '/agregar', name: 'agregar', component: AgregarEventoView }
  ]
})

export default router
