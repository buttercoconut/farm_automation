<template>
  <router-view />
</template>

<script setup lang="ts">
import { createRouter, createWebHistory } from 'vue-router';
import FarmView from './views/FarmView.vue';

const routes = [
  { path: '/', component: FarmView },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
</script>

<style>
/* global styles */
</style>
