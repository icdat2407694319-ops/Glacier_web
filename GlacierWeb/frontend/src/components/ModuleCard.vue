<template>
  <v-card :to="to" class="h-100 module-card card-elevated card-elevated-hover" hover>
    <div class="module-header">
      <v-avatar size="48" class="mr-3" color="primary" variant="tonal">
        <v-icon :icon="icon" color="primary"></v-icon>
      </v-avatar>
      <div class="module-title text-h6">{{ title }}</div>
    </div>
    <div class="module-desc text-body-1">{{ description }}</div>
  </v-card>
</template>

<script>
export default {
  name: 'ModuleCard',
  props: {
    title: { type: String, required: true },
    description: { type: String, required: true },
    icon: { type: String, required: true },
    to: { type: [String, Object], required: true },
  },
}
</script>

<style scoped>
.module-header {
  display: flex;
  align-items: center;
  margin-bottom: 6px;
}

.module-title {
  font-weight: 600;
}

.module-desc {
  color: #475569;
}

.module-card {
  min-height: 140px;
  padding: 18px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  text-align: center;
}

.module-header {
  justify-content: center;
}
</style>