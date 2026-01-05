import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Classification from '../views/Classification.vue'
import Landform from '../views/Landform.vue'
import Disasters from '../views/Disasters.vue'
import ChineseGlaciers from '../views/ChineseGlaciers.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home
  },
  {
    path: '/classification',
    name: 'Classification',
    component: Classification
  },
  {
    path: '/landform',
    name: 'Landform',
    component: Landform
  },
  {
    path: '/disasters',
    name: 'Disasters',
    component: Disasters
  },
  {
    path: '/chinese-glaciers',
    name: 'ChineseGlaciers',
    component: ChineseGlaciers
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router

