<template>
  <div class="image-wrapper">
    <v-img :src="src" :height="height" cover :class="{ rounded }"></v-img>
    <div v-if="label" class="image-label">{{ label }}</div>
  </div>
</template>

<script>
export default {
  name: 'ImageCard',
  props: {
    src: { type: String, required: true },
    label: { type: String, default: '' },
    height: { type: [Number, String], default: 250 },
    rounded: { type: Boolean, default: true },
  },
}
</script>

<style scoped>
.rounded {
  border-radius: 8px;
}
</style>
