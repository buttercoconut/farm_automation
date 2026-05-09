<template>
  <div class="dashboard">
    <h1>Farm Dashboard</h1>
    <SensorData />
  </div>
</template>

<script setup lang="ts">
import SensorData from './SensorData.vue';
</script>

<style scoped>
.dashboard {
  padding: 1rem;
}
</style>
