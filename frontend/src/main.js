import { createApp } from 'vue';
import App from './App.vue';
import router from './App.vue'; // Note: router exported from App.vue

const app = createApp(App);
app.use(router);
app.mount('#app');
