import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import vuetify from './plugins/vuetify'
import './styles/global.scss'
import axios from 'axios'

// 配置axios基础URL
axios.defaults.baseURL = '/api'

const app = createApp(App)

app.use(router)
app.use(vuetify)
app.config.globalProperties.$axios = axios

app.mount('#app')

