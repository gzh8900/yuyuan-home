<template>
  <div class="home-page">
    <!-- Hero -->
    <section class="hero">
      <div class="hero-content">
        <div class="hero-tag">源头工厂 · 直供全球</div>
        <h1>定义家居美学<br><em>从工厂到家的距离</em></h1>
        <p class="hero-subtitle">三十年木作传承 · 2000+ 高端项目案例 · 出口 50+ 国家</p>
        <div class="hero-actions">
          <router-link to="/product" class="btn btn-gold">探索产品<i>→</i></router-link>
          <router-link to="/factory" class="btn btn-outline">走进工厂</router-link>
        </div>
      </div>
    </section>

    <!-- 品牌数据 -->
    <section class="section" style="padding-top:40px;padding-bottom:40px;">
      <div class="stat-grid">
        <div class="stat-item"><div class="stat-number">2000+</div><div class="stat-label">服务项目</div></div>
        <div class="stat-item"><div class="stat-number">30</div><div class="stat-label">年匠心底蕴</div></div>
        <div class="stat-item"><div class="stat-number">98%</div><div class="stat-label">客户满意率</div></div>
        <div class="stat-item"><div class="stat-number">50+</div><div class="stat-label">出口国家</div></div>
      </div>
    </section>

    <!-- 品牌故事 -->
    <section class="section">
      <h2 class="section-title">品牌故事</h2>
      <div class="divider"></div>
      <div class="intro-text">
        <p>御源家居创立于 1996 年，深耕高端家具制造三十年。从最初的木工作坊到如今占地 50000㎡ 的现代化产业基地，我们始终坚持以匠心雕琢每一件家具，以品质赢得每一位客户的信赖。</p>
        <p>作为源头工厂，我们拒绝中间商加价，让高端家居直达每一个家庭。我们的产品远销欧美、中东、东南亚等 50 多个国家和地区，服务过全球超过 2000 个高端项目。</p>
      </div>
      <div class="col-2">
        <div style="background:var(--gray-50);padding:48px;border:1px solid var(--border);text-align:center;">
          <div style="font-size:3rem;margin-bottom:16px;">🏆</div>
          <h3 style="font-size:1.1rem;font-weight:600;color:var(--black);letter-spacing:2px;margin-bottom:8px;">中国驰名商标</h3>
          <p style="color:var(--gray-500);font-size:0.88rem;">广东省著名品牌 · 中国家具协会理事单位</p>
        </div>
        <div style="background:var(--gray-50);padding:48px;border:1px solid var(--border);text-align:center;">
          <div style="font-size:3rem;margin-bottom:16px;">🌍</div>
          <h3 style="font-size:1.1rem;font-weight:600;color:var(--black);letter-spacing:2px;margin-bottom:8px;">全球合作伙伴</h3>
          <p style="color:var(--gray-500);font-size:0.88rem;">与多家国际知名家居品牌建立长期战略合作</p>
        </div>
      </div>
    </section>

    <!-- 精选系列 -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
      <div style="max-width:1400px;margin:0 auto;">
        <h2 class="section-title">精选系列</h2>
        <div class="divider"></div>
        <p class="section-subtitle">新中式 · 轻奢 · 极简 · 美式经典 — 四大风格，满足不同审美需求</p>
        <div class="card-grid">
          <div class="card" v-for="p in hotProducts" :key="p.title">
            <div class="card-img" :style="{ background: p.bg }">{{ p.emoji }}</div>
            <div class="card-body">
              <div class="tag">{{ p.tag }}</div>
              <h3>{{ p.title }}</h3>
              <p>{{ p.desc }}</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 为什么选择御源 -->
    <section class="section">
      <h2 class="section-title">为什么选择御源</h2>
      <div class="divider"></div>
      <div class="col-3">
        <div>
          <div style="font-size:2.8rem;margin-bottom:12px;">🏭</div>
          <h3 style="font-size:1rem;font-weight:600;color:var(--black);letter-spacing:2px;margin-bottom:6px;">前店后厂</h3>
          <p style="color:var(--gray-500);font-size:0.85rem;">源头工厂直供，去掉中间环节，相同品质价格省 30%</p>
        </div>
        <div>
          <div style="font-size:2.8rem;margin-bottom:12px;">🎨</div>
          <h3 style="font-size:1rem;font-weight:600;color:var(--black);letter-spacing:2px;margin-bottom:6px;">原创设计</h3>
          <p style="color:var(--gray-500);font-size:0.85rem;">自有设计团队，每年推出 200+ 新款，拒绝大众化撞款</p>
        </div>
        <div>
          <div style="font-size:2.8rem;margin-bottom:12px;">✅</div>
          <h3 style="font-size:1rem;font-weight:600;color:var(--black);letter-spacing:2px;margin-bottom:6px;">终身质保</h3>
          <p style="color:var(--gray-500);font-size:0.85rem;">柜体 10 年质保，五金终身维护，售后无忧</p>
        </div>
      </div>
    </section>

    <!-- 定制流程概览 -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
      <div style="max-width:1400px;margin:0 auto;text-align:center;">
        <h2 class="section-title">定制服务流程</h2>
        <div class="divider"></div>
        <p class="section-subtitle">六步完成您的专属家居定制方案</p>
        <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:0;border:1px solid var(--border);">
          <div v-for="(s,i) in steps" :key="s" style="background:var(--white);padding:32px 16px;">
            <div style="font-size:1.6rem;font-weight:700;color:var(--gold);margin-bottom:8px;">0{{ i+1 }}</div>
            <div style="font-size:0.85rem;color:var(--black);letter-spacing:1px;">{{ s }}</div>
          </div>
        </div>
      </div>
    </section>

    <!-- 合作伙伴 -->
    <section class="section" style="text-align:center;">
      <h2 class="section-title">合作伙伴</h2>
      <div class="divider"></div>
      <p class="section-subtitle">与国内外知名品牌及地产商保持长期合作</p>
      <div style="display:flex;gap:32px;justify-content:center;flex-wrap:wrap;">
        <div v-for="p in partners" :key="p" style="padding:20px 36px;border:1px solid var(--border);font-size:0.85rem;color:var(--gray-500);letter-spacing:2px;background:var(--white);">{{ p }}</div>
      </div>
    </section>
  </div>
</template>

<script setup>
const hotProducts = [
  { emoji: '🛋️', bg: '#f8f6f4', tag: '轻奢系列', title: '意式极简沙发', desc: '头层牛皮 · 鹅绒填充 · 不锈钢金属脚 · 经典意式线条' },
  { emoji: '🪑', bg: '#f5f2ed', tag: '新中式系列', title: '黑胡桃木圆餐台', desc: '北美 FAS 级黑胡桃 · 传统榫卯 · 1.5m 大台面' },
  { emoji: '🛏️', bg: '#f4f0ea', tag: '轻奢系列', title: '纳帕皮艺软床', desc: '意大利纳帕皮 · 排骨架支撑 · 舒适靠包 · 环保级板材' },
]
const steps = ['需求沟通', '空间测量', '方案设计', '选材打样', '匠心制作', '配送安装']
const partners = ['万科地产', '碧桂园', '绿城中国', '希尔顿酒店', '温德姆酒店', '融创地产', '华润置地', '龙湖集团']
</script>
