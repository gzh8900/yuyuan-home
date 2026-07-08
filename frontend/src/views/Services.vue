<template>
  <div class="page services-page">
    <section class="section">
      <h2 class="section-title">服务项目</h2>
      <div class="service-grid">
        <div class="service-card" v-for="s in services" :key="s.title">
          <div class="service-icon">{{ s.icon }}</div>
          <h3>{{ s.title }}</h3>
          <p>{{ s.desc }}</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
const services = [
  { icon: '🌐', title: '网站建设', desc: '企业官网、电商平台、定制化 Web 应用开发' },
  { icon: '📱', title: '移动开发', desc: 'iOS / Android 原生及跨平台移动应用' },
  { icon: '☁️', title: '云服务', desc: '云端架构设计、部署运维与性能优化' },
  { icon: '🔒', title: '安全服务', desc: '网络安全评估、渗透测试与安全加固' },
  { icon: '📊', title: '数据分析', desc: '商业智能分析、大数据处理与可视化' },
  { icon: '🎯', title: '技术咨询', desc: '技术架构评审、数字化转型规划' },
]
</script>
