<template>
  <div id="app">
    <nav class="navbar" :class="{ scrolled: scrolled }">
      <router-link to="/" class="logo">
        <img src="./assets/logo.svg" alt="御源家居" class="logo-img" />
      </router-link>
      <div class="nav-links">
        <router-link to="/" exact-active-class="active">首页</router-link>
        <router-link to="/product" active-class="active">产品</router-link>
        <router-link to="/factory" active-class="active">工厂</router-link>
        <router-link to="/custom" active-class="active">定制</router-link>
        <router-link to="/contact" active-class="active">联系</router-link>
        <a href="/admin/" class="nav-admin" target="_blank">后台</a>
      </div>
    </nav>
    <main><router-view /></main>
    <footer class="footer">
      <p>© 2026 御源家居 — 源头工厂 · 匠心品质 · 高端定制</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
const scrolled = ref(false)
const handleScroll = () => { scrolled.value = window.scrollY > 20 }
onMounted(() => window.addEventListener('scroll', handleScroll))
onUnmounted(() => window.removeEventListener('scroll', handleScroll))
</script>
