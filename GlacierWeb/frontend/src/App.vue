<template>
  <v-app>
    <v-app-bar color="primary" dark elevation="4" density="comfortable" scroll-behavior="elevate" height="72" class="app-bar-glass">
      <div class="app-bar-inner">
        <div class="brand">
          <v-icon icon="mdi-snowflake" class="mr-2"></v-icon>
          <div class="brand-text">
            <div class="brand-title">冰川科普</div>
            <div class="brand-sub">Glacier Science</div>
          </div>
          <div class="brand-note">
            <div>冰川科普网站 · 普及冰川科学</div>
            
          </div>
        </div>
        <v-spacer></v-spacer>
        <div class="nav-group nav-scroll">
          <v-btn to="/" variant="text" class="nav-pill">首页</v-btn>
          <v-btn to="/classification" variant="text" class="nav-pill">冰川分类</v-btn>
          <v-btn to="/landform" variant="text" class="nav-pill">冰川地貌</v-btn>
          <v-btn to="/disasters" variant="text" class="nav-pill">冰川灾害</v-btn>
          <v-btn to="/chinese-glaciers" variant="text" class="nav-pill">中国著名冰川</v-btn>
        </div>
      </div>
    </v-app-bar>

    <v-main>
      <router-view></router-view>
    </v-main>

    
  </v-app>
</template>

<script>
export default {
  name: 'App',
}
</script>

<style>
#app {
  font-family: 'Noto Sans SC', 'Microsoft YaHei', Arial, sans-serif;
}

.v-main {
  background: transparent;
}
</style>