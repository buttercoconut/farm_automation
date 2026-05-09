<template>
  <div class="sensor-data">
    <h2>Sensor Data</h2>
    <ul>
      <li v-for="(value, key) in sensorValues" :key="key">
        {{ key }}: {{ value }}
      </li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';

const sensorValues = ref<Record<string, number>>({});

// Simulate MQTT subscription
onMounted(() => {
  // In real app, replace with MQTT client logic
  setInterval(() => {
    sensorValues.value = {
      temperature: (20 + Math.random() * 5).toFixed(1),
      humidity: (50 + Math.random() * 10).toFixed(1),
      soilMoisture: (30 + Math.random() * 15).toFixed(1),
    };
  }, 2000);
});
</script>

<style scoped>
.sensor-data {
  border: 1px solid #ccc;
  padding: 1rem;
  margin-top: 1rem;
}
</style>
