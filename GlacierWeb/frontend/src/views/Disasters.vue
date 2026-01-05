<template>
  <div class="page bg-page disasters-page bg-disasters">
    <v-container class="page-inner">
    <v-row>
      <v-col cols="12">
        <h1 class="text-h3 mb-6">与冰川相关的自然灾害</h1>
      </v-col>
    </v-row>

    <v-row v-for="disaster in disasters" :key="disaster.id" class="mb-6">
      <v-col cols="12">
        <v-card class="card-elevated card-elevated-hover">
          <v-card-title class="text-h5">
            <v-icon icon="mdi-alert" color="error" class="mr-2"></v-icon>
            {{ disaster.name }}
          </v-card-title>
          <v-card-text>
            <p class="text-body-1 mb-4">{{ disaster.description }}</p>

            <!-- 类型 -->
            <div v-if="disaster.types" class="mb-4">
              <h3 class="text-h6 mb-2">类型：</h3>
              <v-list density="compact">
                <v-list-item v-for="(type, idx) in disaster.types" :key="idx">
                  <v-list-item-title class="text-body-2">{{ type }}</v-list-item-title>
                </v-list-item>
              </v-list>
            </div>

            <!-- 触发因素 -->
            <div v-if="disaster.triggers" class="mb-4">
              <h3 class="text-h6 mb-2">触发因素：</h3>
              <v-chip-group>
                <v-chip v-for="(trigger, idx) in disaster.triggers" :key="idx" color="warning" variant="outlined">
                  {{ trigger }}
                </v-chip>
              </v-chip-group>
            </div>

            <!-- 危害 -->
            <div v-if="disaster.hazards" class="mb-4">
              <h3 class="text-h6 mb-2">危害：</h3>
              <div v-if="Array.isArray(disaster.hazards)">
                <v-list density="compact">
                  <v-list-item v-for="(hazard, idx) in disaster.hazards" :key="idx">
                    <v-list-item-title class="text-body-2">{{ hazard }}</v-list-item-title>
                  </v-list-item>
                </v-list>
              </div>
              <p v-else class="text-body-2">{{ disaster.hazards }}</p>
            </div>

            <!-- 特点 -->
            <div v-if="disaster.characteristics" class="mb-4">
              <h3 class="text-h6 mb-2">特点：</h3>
              <p class="text-body-2">{{ disaster.characteristics }}</p>
            </div>

            <!-- 事实 -->
            <div v-if="disaster.facts" class="mb-4">
              <h3 class="text-h6 mb-2">事实：</h3>
              <v-list density="compact">
                <v-list-item v-for="(fact, idx) in disaster.facts" :key="idx">
                  <v-list-item-title class="text-body-2">{{ fact }}</v-list-item-title>
                </v-list-item>
              </v-list>
            </div>

            <!-- 典型案例 -->
            <div v-if="disaster.cases && disaster.cases.length > 0" class="mb-4">
              <h3 class="text-h6 mb-2">典型案例：</h3>
              <v-timeline density="compact" side="end">
                <v-timeline-item
                  v-for="(caseItem, idx) in disaster.cases"
                  :key="idx"
                  size="small"
                  dot-color="error"
                >
                  <v-card class="card-elevated card-elevated-hover">
                    <v-card-title class="text-subtitle-1">
                      {{ caseItem.year }} - {{ caseItem.location }}
                    </v-card-title>
                    <v-card-text class="text-body-2">
                      {{ caseItem.description }}
                    </v-card-text>
                  </v-card>
                </v-timeline-item>
              </v-timeline>
            </div>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
    </v-container>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'Disasters',
  data() {
    return {
      disasters: []
    }
  },
  mounted() {
    this.fetchData()
  },
  methods: {
    async fetchData() {
      try {
        const response = await axios.get('/disasters')
        this.disasters = response.data
      } catch (error) {
        console.error('获取灾害数据失败:', error)
      }
    }
  }
}
</script>

<style scoped>
.disasters-page {
  min-height: 100vh;
  padding: 20px 0;
}



/* 字体美化 */
 
</style>