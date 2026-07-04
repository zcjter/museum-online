import { createRouter, createWebHistory } from 'vue-router'
import MuseumList from '../views/MuseumList.vue'
import MuseumDetail from '../views/MuseumDetail.vue'
import ArtifactDetail from '../views/ArtifactDetail.vue'
import Login from '../views/Login.vue'

const routes = [
  {
    path: '/',
    name: 'MuseumList',
    component: MuseumList
  },
  {
    path: '/museum/:id',
    name: 'MuseumDetail',
    component: MuseumDetail
  },
  {
    path: '/museum/:museumId/artifact/:id',
    name: 'ArtifactDetail',
    component: ArtifactDetail
  },
  {
    path: '/login',
    name: 'Login',
    component: Login
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router