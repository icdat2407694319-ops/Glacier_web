<template>
  <div class="page bg-page classification-page bg-classification">
    <v-container class="page-inner">
      <v-row class="align-center">
        <v-col cols="12" class="d-flex justify-space-between align-center flex-wrap">
          <h1 class="text-h3 mb-6 mr-4">冰川分类</h1>
          <!-- 顶部横向导航菜单 -->
          <div class="menu-tabs">
            <v-btn
              :class="{ 'active-tab': activeSection === 'morphology' }"
              @click="activeSection = 'morphology'"
              text
              rounded
              class="menu-btn"
            >
              按形态和规模分类
            </v-btn>
            <v-btn
              :class="{ 'active-tab': activeSection === 'temperature' }"
              @click="activeSection = 'temperature'"
              text
              rounded
              class="menu-btn"
            >
              按物理性质/温度分类
            </v-btn>
            <v-btn
              :class="{ 'active-tab': activeSection === 'other' }"
              @click="activeSection = 'other'"
              text
              rounded
              class="menu-btn"
            >
              其他分类方式
            </v-btn>
          </div>
        </v-col>
      </v-row>

      <v-row>
        <!-- 内容区域 -->
        <v-col cols="12">
          <!-- 按形态分类 -->
          <div v-show="activeSection === 'morphology'">
            <v-row v-for="item in morphologyData" :key="item.id" class="mb-6">
              <v-col cols="12">
                <v-card class="card-elevated card-elevated-hover">
                  <v-card-title class="text-h5">{{ item.name }}</v-card-title>
                  <v-card-text>
                    <p class="text-body-1 mb-4">{{ item.description }}</p>

                    <!-- 子类型 -->
                    <div v-if="item.subtypes" class="mb-4">
                      <v-expansion-panels>
                        <v-expansion-panel v-for="subtype in item.subtypes" :key="subtype.name">
                          <v-expansion-panel-title>{{ subtype.name }}</v-expansion-panel-title>
                          <v-expansion-panel-text>
                            <p class="mb-2">{{ subtype.description }}</p>
                            <v-row>
                              <v-col cols="12" md="6" v-for="(img, idx) in subtype.images" :key="idx">
                                <ImageCard :src="getImageUrl('classification', img)" :label="getImageName(img)" height="300" />
                              </v-col>
                            </v-row>
                          </v-expansion-panel-text>
                        </v-expansion-panel>
                      </v-expansion-panels>
                    </div>

                    <!-- 图片展示 -->
                    <v-row v-if="item.images && item.images.length > 0">
                      <v-col cols="12" md="6" v-for="(img, idx) in item.images" :key="idx">
                        <ImageCard :src="getImageUrl('classification', img)" :label="getImageName(img)" height="300" />
                      </v-col>
                    </v-row>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </div>

          <!-- 按温度分类 -->
          <div v-show="activeSection === 'temperature'">
            <v-row v-for="item in temperatureData" :key="item.id" class="mb-6">
              <v-col cols="12">
                <v-card class="card-elevated card-elevated-hover">
                  <v-card-title class="text-h5">{{ item.name }}</v-card-title>
                  <v-card-text>
                    <p class="text-body-1 mb-4">{{ item.description }}</p>
                    <v-row>
                      <v-col cols="12" md="6" v-for="(img, idx) in item.images" :key="idx">
                        <ImageCard :src="getImageUrl('classification', img)" :label="getImageName(img)" height="300" />
                      </v-col>
                    </v-row>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </div>

          <!-- 其他分类方式 -->
          <div v-show="activeSection === 'other'">
            <v-row>
              <v-col cols="12">
                <v-card class="card-elevated card-elevated-hover">
                  <v-card-text>
                    <div class="other-classification-content">
                      <div class="classification-section mb-6">
                        <h2 class="text-h5 mb-2">1. 按气候条件分类</h2>
                        <p class="text-body-1 mb-3">
                          根据冰川所处的气候环境，可以分为以下几种类型：
                        </p>
                        <ul class="ml-4 mb-4">
                          <li class="text-body-1 mb-2"><strong>极地冰川：</strong>分布在极地地区，常年处于严寒环境中，如南极冰盖和格陵兰冰盖。</li>
                          <li class="text-body-1 mb-2"><strong>亚极地冰川：</strong>位于高纬度但非极地的寒冷地区，如阿拉斯加、加拿大北部等地的冰川。</li>
                          <li class="text-body-1 mb-2"><strong>温极地冰川：</strong>介于极地和温带之间，具有过渡性特征的冰川。</li>
                          <li class="text-body-1"><strong>温带冰川：</strong>分布在中纬度山区，受季节变化影响较大，如欧洲阿尔卑斯山、中国西部山区的冰川。</li>
                        </ul>
                      </div>

                      <div class="classification-section mb-6">
                        <h2 class="text-h5 mb-2">2. 按补给源分类</h2>
                        <p class="text-body-1 mb-3">
                          根据冰川的主要物质来源，可分为以下几类：
                        </p>
                        <ul class="ml-4 mb-4">
                          <li class="text-body-1 mb-2"><strong>降水补给型：</strong>主要依靠降雪积累形成，是最常见的冰川类型。</li>
                          <li class="text-body-1 mb-2"><strong>雪崩补给型：</strong>主要由山坡上的雪崩物质堆积而成，常见于陡峭山区。</li>
                          <li class="text-body-1"><strong>混合补给型：</strong>兼具降水和雪崩等多种补给来源的冰川。</li>
                        </ul>
                      </div>

                      <div class="classification-section">
                        <h2 class="text-h5 mb-2">3. 按末端位置分类</h2>
                        <p class="text-body-1 mb-3">
                          根据冰川末端所处的地理位置，可以区分为：
                        </p>
                        <ul class="ml-4">
                          <li class="text-body-1 mb-2"><strong>陆地冰川：</strong>末端终止在陆地上，这是最常见的类型。</li>
                          <li class="text-body-1 mb-2"><strong>湖泊冰川：</strong>末端流入湖泊中，形成独特的湖滨冰川景观。</li>
                          <li class="text-body-1"><strong>海洋冰川：</strong>末端延伸至海洋中，如阿拉斯加的潮汐冰川，这类冰川常发生壮观的冰崩现象。</li>
                        </ul>
                      </div>
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </div>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script>
import axios from 'axios'
import ImageCard from '../components/ImageCard.vue'

export default {
  name: 'Classification',
  components: { ImageCard },
  data() {
    return {
      morphologyData: [],
      temperatureData: [],
      activeSection: 'morphology' // 默认显示形态分类
    }
  },
  mounted() {
    this.fetchData()
  },
  methods: {
    async fetchData() {
      try {
        const response = await axios.get('/classification')
        this.morphologyData = response.data.morphology
        this.temperatureData = response.data.temperature
      } catch (error) {
        console.error('获取分类数据失败:', error)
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
.classification-page {
  min-height: 100vh;
  padding: 20px 0;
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
  min-width: 150px;
  justify-content: center;
  font-size: 0.95rem;
}

.active-tab {
  background-color: #1976d2 !important;
  color: white !important;
}

.other-classification-content h2 {
  font-size: 1.8rem !important;
  font-weight: 600;
  color: #333;
}

.other-classification-content h3 {
  font-size: 1.4rem !important;
  font-weight: 600;
  color: #555;
}

.other-classification-content p,
.other-classification-content li {
  font-size: 1.1rem !important;
  line-height: 1.6;
}

.classification-section {
  padding: 16px 0;
}

/* 字体美化 */
@media (max-width: 768px) {
  .menu-tabs {
    width: 100%;
    margin-top: 16px;
  }

  .menu-btn {
    flex: 1;
    min-width: auto;
  }

  .other-classification-content h2 {
    font-size: 1.5rem !important;
  }

  .other-classification-content h3 {
    font-size: 1.2rem !important;
  }

  .other-classification-content p,
  .other-classification-content li {
    font-size: 1rem !important;
  }
}
</style>