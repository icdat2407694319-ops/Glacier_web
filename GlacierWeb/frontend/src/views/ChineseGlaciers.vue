<template>
  <div class="page bg-page chinese-glaciers-page bg-chinese">
    <v-container class="page-inner">
    <v-row>
      <v-col cols="12">
        <h1 class="text-h3 mb-6">中国著名冰川百科</h1>
      </v-col>
    </v-row>

    <!-- 总体概况 -->
    <v-row class="mb-6">
      <v-col cols="12">
        <v-card color="primary" dark class="card-elevated card-elevated-hover">
          <v-card-title class="text-h4">总体概况</v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="3">
                <v-card color="white" class="text-center card-elevated card-elevated-hover">
                  <v-card-text>
                    <div class="text-h4">{{ formatNumber(overview.total) }}</div>
                    <div class="text-body-2">冰川总数（条）</div>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="3">
                <v-card color="white" class="text-center card-elevated card-elevated-hover">
                  <v-card-text>
                    <div class="text-h4">{{ formatNumber(overview.area) }}</div>
                    <div class="text-body-2">总面积（平方公里）</div>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="3">
                <v-card color="white" class="text-center card-elevated card-elevated-hover">
                  <v-card-text>
                    <div class="text-h4">{{ formatNumber(overview.volume) }}</div>
                    <div class="text-body-2">冰储量（立方千米）</div>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="3">
                <v-card color="white" class="text-center card-elevated card-elevated-hover">
                  <v-card-text>
                    <div class="text-h4">40%</div>
                    <div class="text-body-2">占亚洲冰川比例</div>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
            <v-row class="mt-4">
              <v-col cols="12">
                <p class="text-body-1">{{ overview.distribution }}</p>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="12" md="4" v-for="type in overview.types" :key="type.name">
                <v-chip color="white" variant="outlined" class="ma-1">
                  {{ type.name }}：{{ type.percentage }}%（{{ type.region }}）
                </v-chip>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- 区域展示 -->
      <v-row v-if="regions && regions.length > 0" class="mb-6">
        <v-col cols="12">
          <h2 class="text-h4 mb-4">主要冰川区域</h2>
        </v-col>
        <v-col cols="12" md="6" v-for="region in regions" :key="region.name" class="mb-4">
          <v-card class="card-elevated card-elevated-hover h-100">
            <v-card-title>{{ region.name }}</v-card-title>
            <v-card-text>
              <p class="mb-2">{{ region.description }}</p>
              <v-row>
                <v-col cols="12" md="6" v-for="(img, idx) in region.images" :key="idx">
                  <ImageCard :src="getImageUrl(img)" :label="getImageName(img)" height="200" />
                </v-col>
              </v-row>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

    <!-- 著名冰川 -->
    <v-row>
      <v-col cols="12">
        <h2 class="text-h4 mb-4">著名冰川</h2>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" md="6" lg="4" v-for="glacier in glaciers" :key="glacier.id" class="mb-4">
        <v-card class="h-100 card-elevated card-elevated-hover" hover>
          <ImageCard v-if="glacier.images && glacier.images.length > 0" :src="getImageUrl(glacier.images[0])" :label="getImageName(glacier.images[0])" height="250" />
          <v-card-title>{{ glacier.name }}</v-card-title>
          <v-card-subtitle>
            <v-icon icon="mdi-map-marker" size="small" class="mr-1"></v-icon>
            {{ glacier.region }}
          </v-card-subtitle>
          <v-card-text>
            <p class="text-body-2">{{ glacier.description }}</p>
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
  name: 'ChineseGlaciers',
  components: { ImageCard },
  data() {
    return {
      overview: {
        total: 0,
        area: 0,
        volume: 0,
        distribution: '',
        types: []
      },
      glaciers: [],
      regions: []
    }
  },
  mounted() {
    this.fetchData()
  },
  methods: {
    async fetchData() {
      try {
        const response = await axios.get('/chinese-glaciers')
        this.overview = response.data.overview
        this.glaciers = response.data.glaciers
        this.regions = response.data.regions
      } catch (error) {
        console.error('获取中国冰川数据失败:', error)
        // 设置默认值，避免页面显示错误
        this.overview = {
          total: 69000,
          area: 46000,
          volume: 4200,
          distribution: '中国冰川主要分布在青藏高原、天山、昆仑山、祁连山等地区，其中青藏高原冰川数量最多，占全国冰川总数的80%以上。',
          types: [
            { name: '山谷冰川', percentage: 45, region: '青藏高原' },
            { name: '冰斗冰川', percentage: 30, region: '天山' },
            { name: '悬冰川', percentage: 15, region: '昆仑山' },
            { name: '平顶冰川', percentage: 10, region: '祁连山' }
          ]
        }
      }
    },
    getImageUrl(filename) {
      return `/api/images/${encodeURIComponent(filename)}`
    },
    formatNumber(num) {
      if (num === undefined || num === null) {
        return '0'
      }
      return num.toLocaleString('zh-CN')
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
.chinese-glaciers-page {
  min-height: 100vh;
  padding: 20px 0;
}

 



/* 字体美化 */
 
</style>