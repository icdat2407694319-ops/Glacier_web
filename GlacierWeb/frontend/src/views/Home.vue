<template>
  <div class="page bg-page home-page bg-home">
    <v-container class="home-container">
      <v-row>
        <v-col cols="13">
          <v-sheet class="hero card-elevated" color="white">
            <div class="hero-content">
              <div class="hero-title">
                <v-icon icon="mdi-snowflake" size="36" class="mr-2" color="primary"></v-icon>
                走近冰川
              </div>
              <div class="hero-subtitle">
                探索冰川的形成、分类、地貌与灾害，认识中国著名冰川
              </div>
              <div class="cta-group">
                <v-btn to="/classification" color="primary" class="mr-2">浏览分类</v-btn>
                <v-btn to="/chinese-glaciers" variant="outlined" color="primary">中国冰川</v-btn>
              </div>
            </div>
          </v-sheet>
        </v-col>
      </v-row>

      <v-row class="mb-6">
        <v-col cols="12" md="6" lg="3" v-for="card in cards" :key="card.title">
          <ModuleCard :title="card.title" :description="card.description" :icon="card.icon" :to="card.route" />
        </v-col>
      </v-row>

      <v-row class="mb-4">
        <v-col cols="12" md="7">
          <v-card class="card-elevated">
            <v-card-title class="text-h5">关于冰川</v-card-title>
            <v-card-text>
              <p class="text-body-1 mb-3">
                冰川是由高纬度或高海拔地区的大量积雪，经过压实、重结晶等一系列物理过程逐渐形成的具有可塑性的巨大冰体，它仿佛凝固在陆地上的蓝色河流，在自身重力和压力的作用下，会以极其缓慢的速度向下流动。全球冰川总面积约占陆地面积的 10%，主要分布在南极大陆、格陵兰岛等极地地区，以及喜马拉雅山脉、阿尔卑斯山脉等高山区域。冰川不仅是地球上重要的淡水资源库，储存了全球约 70% 的淡水，其消长变化还与全球气候紧密相连 —— 气候变暖会导致冰川加速消融，引发海平面上升、冰川泥石流等一系列生态和地质问题；而气候变冷时，冰川则会不断扩张，塑造出冰蚀湖、U 型谷、角峰等独特的冰川地貌。此外，冰川的流动过程还会对地表进行强烈的侵蚀与搬运，携带的岩石碎屑在冰川末端堆积，形成终碛垄、侧碛堤等堆积地貌，见证着地球亿万年的地质变迁。
              </p>
              <v-list density="compact">
                <v-list-item>
                  <v-list-item-title class="text-body-2">形成条件：低温、充足降雪、适宜地形</v-list-item-title>
                </v-list-item>
                <v-list-item>
                  <v-list-item-title class="text-body-2">地貌作用：塑造冰斗、U 型谷等独特地貌</v-list-item-title>
                </v-list-item>
                <v-list-item>
                  <v-list-item-title class="text-body-2">功能角色：反射辐射、记录气候、滋养干旱地区</v-list-item-title>
                </v-list-item>
              </v-list>
            </v-card-text>
          </v-card>
        </v-col>
        <v-col cols="12" md="5">
          <v-carousel
            height="380"
            :show-arrows="false"
            hide-delimiter-background
            delimiter-icon="mdi-circle"
            :interval="2000"
            cycle
            continuous
            style="border-radius: 14px;"
          >
            <v-carousel-item>
              <v-img
                :src="require('@/background/1.png')"
                cover
                style="height: 400px;"
              ></v-img>
            </v-carousel-item>
            <v-carousel-item>
              <v-img
                :src="require('@/background/2.png')"
                cover
                style="height: 400px;"
              ></v-img>
            </v-carousel-item>
            <v-carousel-item>
              <v-img
                :src="require('@/background/3.png')"
                cover
                style="height: 400px;"
              ></v-img>
            </v-carousel-item>
            <v-carousel-item>
              <v-img
                :src="require('@/background/4.png')"
                cover
                style="height: 400px;"
              ></v-img>
            </v-carousel-item>
            <v-carousel-item>
              <v-img
                :src="require('@/background/5.png')"
                cover
                style="height: 400px;"
              ></v-img>
            </v-carousel-item>
          </v-carousel>
        </v-col>
      </v-row>


    </v-container>
  </div>
</template>

<script>
import ModuleCard from '../components/ModuleCard.vue'

export default {
  name: 'Home',
  components: { ModuleCard },
  data() {
    return {
      cards: [
        {
          title: '冰川分类',
          description: '了解按形态、温度等不同方式分类的冰川类型',
          icon: 'mdi-shape',
          route: '/classification'
        },
        {
          title: '冰川地貌',
          description: '探索冰川形成的各种地貌特征',
          icon: 'mdi-terrain',
          route: '/landform'
        },
        {
          title: '冰川灾害',
          description: '认识与冰川相关的自然灾害及其影响',
          icon: 'mdi-alert',
          route: '/disasters'
        },
        {
          title: '中国著名冰川',
          description: '了解中国境内的著名冰川景观',
          icon: 'mdi-map-marker',
          route: '/chinese-glaciers'
        }
      ]
    }
  }
}
</script>

<style scoped>
.home-page {
  min-height: 100vh;
  padding: 0;
  display: flex;
  align-items: center;
}

.home-container {
  height: 100vh;
  overflow: hidden;
  padding: 20px;
  display: flex;
  flex-direction: column;
}

.hero {
  padding: 36px 28px;
  border-radius: 16px;
  background: linear-gradient(180deg, rgba(45,156,219,0.12), rgba(255,255,255,0.9));
}

.hero-content {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.hero-title {
  font-size: 32px;
  font-weight: 700;
  line-height: 1.2;
  color: #0f172a;
  display: flex;
  align-items: center;
  margin-bottom: 8px;
}

.hero-subtitle {
  font-size: 16px;
  color: #334155;
  margin-bottom: 16px;
}

.cta-group {
  display: flex;
  align-items: center;
}

.footer-text {
  text-align: center;
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.85rem;
  line-height: 1.5;
  padding: 10px;
  margin-top: auto;
}

/* 字体美化 */


/* 调整间距，使布局更紧凑 */
.v-row {
  margin-bottom: 8px;
}

.v-col {
  padding: 4px;
}
</style>