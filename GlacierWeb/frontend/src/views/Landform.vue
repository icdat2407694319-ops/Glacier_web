<template>
  <div class="page bg-page landform-page bg-landform">
    <v-container class="page-inner">
      <v-row class="align-center">
        <v-col cols="12" class="d-flex justify-space-between align-center flex-wrap">
          <h1 class="text-h3 mb-6 mr-4">冰川地貌</h1>
          <!-- 顶部横向导航菜单 -->
          <div class="menu-tabs">
            <v-btn
              :class="{ 'active-tab': activeSection === 'erosion' }"
              @click="activeSection = 'erosion'"
              text
              rounded
              class="menu-btn"
            >
              冰蚀地貌
            </v-btn>
            <v-btn
              :class="{ 'active-tab': activeSection === 'moraine' }"
              @click="activeSection = 'moraine'"
              text
              rounded
              class="menu-btn"
            >
              冰碛地貌
            </v-btn>
            <v-btn
              :class="{ 'active-tab': activeSection === 'surface' }"
              @click="activeSection = 'surface'"
              text
              rounded
              class="menu-btn"
            >
              冰面地貌
            </v-btn>
          </div>
        </v-col>
      </v-row>

      <!-- 冰蚀地貌 -->
      <v-row v-show="activeSection === 'erosion'">
        <v-col cols="12">
          <h2 class="text-h4 mb-4">一、冰蚀地貌（冰川"雕刻"的作品）</h2>
        </v-col>
      </v-row>

      <v-row v-show="activeSection === 'erosion'">
        <v-col cols="12" md="6" v-for="item in erosionData" :key="item.id" class="mb-4">
          <v-card class="h-100 card-elevated card-elevated-hover">
            <ImageCard v-if="item.images && item.images.length > 0" :src="getImageUrl('Landform', item.images[0])" :label="getImageName(item.images[0])" height="250" />
            <v-card-title>{{ item.name }}</v-card-title>
            <v-card-text>
              <p>{{ item.description }}</p>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <!-- 冰碛地貌 -->
      <v-row v-show="activeSection === 'moraine'" class="mt-8">
        <v-col cols="12">
          <h2 class="text-h4 mb-4">二、冰碛地貌（冰川"搬运"的产物）</h2>
        </v-col>
      </v-row>

      <v-row v-show="activeSection === 'moraine'">
        <v-col cols="12" md="6" v-for="item in moraineData" :key="item.id" class="mb-4">
          <v-card class="h-100 card-elevated card-elevated-hover">
            <ImageCard v-if="item.images && item.images.length > 0" :src="getImageUrl('Landform', item.images[0])" :label="getImageName(item.images[0])" height="250" />
            <v-card-title>{{ item.name }}</v-card-title>
            <v-card-text>
              <p>{{ item.description }}</p>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <!-- 冰面地貌 -->
      <v-row v-show="activeSection === 'surface'" class="mt-8">
        <v-col cols="12">
          <h2 class="text-h4 mb-4">三、冰面地貌</h2>
        </v-col>
      </v-row>

      <v-row v-show="activeSection === 'surface'">
        <v-col cols="12" md="6" v-for="item in surfaceData" :key="item.id" class="mb-4">
          <v-card class="h-100 card-elevated card-elevated-hover">
            <ImageCard v-if="item.images && item.images.length > 0" :src="getImageUrl('Landform', item.images[0])" :label="getImageName(item.images[0])" height="250" />
            <v-card-title>{{ item.name }}</v-card-title>
            <v-card-text>
              <p>{{ item.description }}</p>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script>
import axios from 'axios'
import ImageCard from '../components/ImageCard.vue'

export default {
  name: 'Landform',
  components: { ImageCard },
  data() {
    return {
      erosionData: [],
      moraineData: [],
      surfaceData: [],
      activeSection: 'erosion' // 默认显示冰蚀地貌
    }
  },
  mounted() {
    this.fetchData()
  },
  methods: {
    async fetchData() {
      try {
        const response = await axios.get('/landform')
        this.erosionData = response.data.erosion
        this.moraineData = response.data.moraine
        this.surfaceData = response.data.surface
      } catch (error) {
        console.error('获取地貌数据失败:', error)
      }
    },
    getImageUrl(category, filename) {
      return `/api/images/${category}/${encodeURIComponent(filename)}`
    },
    getImageName(filename) {
      // 从文件名中提取地点名称
      let name = filename.replace(/\.(png|jpg|jpeg)$/i, '')

      // 如果有中文括号，提取括号内的内容
      const chineseBracketMatch = name.match(/（([^）]+)）/);
      if (chineseBracketMatch) {
        return chineseBracketMatch[1].trim();
      }

      // 如果有英文括号，提取括号内的内容
      const bracketMatch = name.match(/\(([^)]+)\)/);
      if (bracketMatch) {
        return bracketMatch[1].trim();
      }

      // 如果有"-"，提取"-"后面的内容
      if (name.includes('-')) {
        const parts = name.split('-');
        return parts[parts.length - 1].trim();
      }

      // 如果格式是"类型+数字+地点"，提取数字后面的部分
      const numberMatch = name.match(/\d+([^0-9]+)$/);
      if (numberMatch) {
        return numberMatch[1].trim();
      }

      // 默认返回去掉扩展名的文件名
      return name.trim();
    }
  }
}
</script>

<style scoped>
.landform-page {
  min-height: 100vh;
  padding: 20px 0;
  font-family: 'Noto Sans SC', sans-serif;
}

.page-inner > .v-row:first-child {
  margin-bottom: 24px;
}

.menu-tabs {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

.menu-btn {
  font-weight: 500;
  padding: 8px 16px !important;
  min-width: 120px;
  justify-content: center;
  font-size: 0.95rem;
}

.active-tab {
  background-color: #1976d2 !important;
  color: white !important;
}

/* 字体美化 */

/* 响应式设计 */
@media (max-width: 768px) {
  .menu-tabs {
    width: 100%;
    margin-top: 16px;
  }

  .menu-btn {
    flex: 1;
    min-width: auto;
  }
}
</style>