import { createVuetify } from 'vuetify'
import * as components from 'vuetify/components'
import * as directives from 'vuetify/directives'
import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'

export default createVuetify({
  components,
  directives,
  theme: {
    defaultTheme: 'light',
    themes: {
      light: {
        colors: {
          primary: '#2D9CDB',
          secondary: '#1F2A37',
          accent: '#91D5FF',
          error: '#EF4444',
          info: '#38BDF8',
          success: '#22C55E',
          warning: '#F59E0B',
        },
      },
    },
  },
})

