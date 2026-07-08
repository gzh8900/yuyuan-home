<template>
  <div class="product-page">
    <div class="page-header">
      <h1>产品中心</h1>
      <p>PRODUCTS — 轻奢 · 新中式 · 极简 · 美式经典</p>
    </div>

    <!-- 分类导航 -->
    <section class="section" style="padding-top:48px;padding-bottom:24px;">
      <div style="display:flex;gap:0;border:1px solid var(--border);width:fit-content;margin:0 auto;">
        <button v-for="cat in categories" :key="cat"
          @click="activeCat = cat"
          :style="{
            background: activeCat === cat ? 'var(--black)' : 'var(--white)',
            color: activeCat === cat ? 'var(--white)' : 'var(--gray-700)',
            border: 'none',
            padding: '12px 32px',
            cursor: 'pointer',
            fontSize: '0.85rem',
            letterSpacing: '2px',
            transition: 'var(--transition)',
            borderRight: '1px solid var(--border)'
          }">
          {{ cat }}
        </button>
      </div>
    </section>

    <!-- 产品网格 -->
    <section class="section" style="padding-top:40px;">
      <div class="card-grid">
        <div class="card" v-for="p in filtered" :key="p.title">
          <div class="card-img" :style="{ background: p.bg }">{{ p.emoji }}</div>
          <div class="card-body">
            <div class="tag">{{ p.cat }}</div>
            <h3>{{ p.title }}</h3>
            <p>{{ p.desc }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 爆款推荐表 -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
      <div style="max-width:1400px;margin:0 auto;">
        <h2 class="section-title">爆款推荐</h2>
        <div class="divider"></div>
        <p class="section-subtitle">本月最受欢迎单品，品质与性价比之选</p>
        <table class="data-table">
          <thead>
            <tr><th>产品</th><th>分类</th><th>材质</th><th>规格</th><th>起订量</th></tr>
          </thead>
          <tbody>
            <tr v-for="h in hotList" :key="h.name">
              <td style="font-weight:600;color:var(--black);">{{ h.name }}</td>
              <td>{{ h.cat }}</td>
              <td>{{ h.material }}</td>
              <td>{{ h.size }}</td>
              <td>{{ h.moq }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- 材质说明 -->
    <section class="section">
      <h2 class="section-title">精选材质</h2>
      <div class="divider"></div>
      <p class="section-subtitle">全球严选原料，从源头保证品质</p>
      <div class="col-3">
        <div v-for="m in materials" :key="m.name">
          <div style="font-size:2.4rem;margin-bottom:8px;">{{ m.emoji }}</div>
          <h3 style="font-size:1rem;font-weight:600;color:var(--black);letter-spacing:1px;margin-bottom:4px;">{{ m.name }}</h3>
          <div style="font-size:0.72rem;color:var(--gold);letter-spacing:2px;margin-bottom:4px;">{{ m.origin }}</div>
          <p style="color:var(--gray-500);font-size:0.85rem;">{{ m.desc }}</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const categories = ['全部', '沙发', '餐桌', '床具', '柜类', '茶台']
const activeCat = ref('全部')

const products = [
  { emoji: '🛋️', bg: '#f8f6f4', cat: '沙发', title: '意式极简三人沙发', desc: '头层牛皮 · 鹅绒填充 · 不锈钢金属脚 · 深灰/咖色可选' },
  { emoji: '🛋️', bg: '#f5f2ed', cat: '沙发', title: '美式经典布艺沙发', desc: '高精密棉麻面料 · 羽绒+高弹海绵复合坐垫 · 可拆洗' },
  { emoji: '🛋️', bg: '#f4f0ea', cat: '沙发', title: '新中式实木沙发组合', desc: '非洲乌金木 · 手工雕刻纹路 · 配长茶几+角几' },
  { emoji: '🛋️', bg: '#f8f4ee', cat: '沙发', title: '意式轻奢真皮沙发', desc: '进口头层牛皮 · 分段式靠包 · 镀金金属脚' },
  { emoji: '🛋️', bg: '#f3efe9', cat: '沙发', title: '现代极简科技布沙发', desc: '科技布面料 · 防水防污 · 可储物 · 小户型首选' },
  { emoji: '🪑', bg: '#f5f2ed', cat: '餐桌', title: '黑胡桃木圆餐台', desc: '北美 FAS 级黑胡桃 · 传统榫卯结构 · 配 6 椅' },
  { emoji: '🪑', bg: '#f8f4ee', cat: '餐桌', title: '意大利岩板电动餐桌', desc: '进口岩板台面 · 智能电动旋转 · 不锈钢底座' },
  { emoji: '🪑', bg: '#f4f0ea', cat: '餐桌', title: '天然大理石餐桌', desc: '天然大理石 · 黄铜色不锈钢底座 · 1.8m' },
  { emoji: '🪑', bg: '#f3efe9', cat: '餐桌', title: '新中式实木长桌', desc: '非洲乌金木 · 2.4m 大长桌 · 配 8 椅 · 适合大家庭' },
  { emoji: '🛏️', bg: '#f4f0ea', cat: '床具', title: '纳帕皮艺软床', desc: '意大利纳帕皮 · 排骨架 · 舒适大靠包 · 环保板材' },
  { emoji: '🛏️', bg: '#f8f6f4', cat: '床具', title: '新中式实木大床', desc: '北美红橡木 · 榫卯结构 · 经典明式线条' },
  { emoji: '🛏️', bg: '#f5f2ed', cat: '床具', title: '意式极简布艺床', desc: '科技布面料 · 可拆洗 · 带液压储物' },
  { emoji: '🛏️', bg: '#f8f4ee', cat: '床具', title: '轻奢真皮床', desc: '头层牛皮 · 菱形格工艺 · 氛围灯带 · 齐边款' },
  { emoji: '🗄️', bg: '#f8f6f4', cat: '柜类', title: '黑胡桃木电视柜', desc: '北美黑胡桃 · 2.4m · 极简设计 · 隐形拉手' },
  { emoji: '🗄️', bg: '#f5f2ed', cat: '柜类', title: '轻奢玄关柜', desc: '实木多层板 · 镀金拉手 · 内置氛围灯带' },
  { emoji: '🗄️', bg: '#f4f0ea', cat: '柜类', title: '新中式书柜', desc: '乌金木 · 玻璃柜门 · 可自由组合 · 整墙款' },
  { emoji: '🗄️', bg: '#f8f4ee', cat: '柜类', title: '意式极简衣柜', desc: '进口爱格板 · 平板门 · 通顶设计 · 内部自由分区' },
  { emoji: '🗄️', bg: '#f3efe9', cat: '柜类', title: '美式经典餐边柜', desc: '红橡木 · 双开门+抽屉 · 可做酒柜' },
  { emoji: '🍵', bg: '#f4f0ea', cat: '茶台', title: '印尼黑檀木茶台', desc: '印尼黑檀 · 配茶盘 · 自动上水功能 · 1.6m' },
  { emoji: '🍵', bg: '#f8f4ee', cat: '茶台', title: '岩板功夫茶台', desc: '岩板台面 · 嵌入式电陶炉 · 储物柜一体' },
  { emoji: '🍵', bg: '#f3efe9', cat: '茶台', title: '根雕茶台', desc: '古树根雕 · 自然形态 · 独一无二 · 收藏级' },
  { emoji: '🍵', bg: '#f8f6f4', cat: '茶台', title: '新中式实木茶台', desc: '非洲乌金木 · 配茶椅 5 张 · 简约大气' },
]

const filtered = computed(() =>
  activeCat.value === '全部' ? products : products.filter(p => p.cat === activeCat.value)
)

const hotList = [
  { name: '意式极简三人沙发', cat: '沙发', material: '头层牛皮+鹅绒', size: '220×95×75cm', moq: '1 起' },
  { name: '黑胡桃木圆餐台', cat: '餐桌', material: '北美黑胡桃', size: 'D150×H75cm', moq: '1 起' },
  { name: '纳帕皮艺软床', cat: '床具', material: '纳帕皮+实木框架', size: '180×200cm', moq: '1 起' },
  { name: '岩板电动餐桌', cat: '餐桌', material: '进口岩板+不锈钢', size: 'D160cm', moq: '2 起' },
  { name: '黑胡桃木电视柜', cat: '柜类', material: '北美黑胡桃', size: '240×40×45cm', moq: '1 起' },
  { name: '印尼黑檀木茶台', cat: '茶台', material: '印尼黑檀', size: '160×80×75cm', moq: '1 起' },
]

const materials = [
  { emoji: '🌳', origin: '北美进口', name: '黑胡桃木', desc: 'FAS 级 · 纹理优美 · 稳定性极佳 · 家具木材中的"黑金"' },
  { emoji: '🪵', origin: '非洲进口', name: '乌金木', desc: '百年成材 · 金丝纹理 · 硬度高 · 耐磨耐腐蚀' },
  { emoji: '🌲', origin: '北美进口', name: '红橡木', desc: '坚硬耐磨 · 山形纹理 · 性价比首选' },
  { emoji: '🪨', origin: '意大利进口', name: '天然岩板', desc: '耐 1200°C 高温 · 零渗透 · 食品级 · 环保健康' },
  { emoji: '💎', origin: '意大利进口', name: '天然大理石', desc: '取材名矿 · 独有无二纹理 · 天然奢华质感' },
  { emoji: '🐂', origin: '意大利进口', name: '纳帕真皮', desc: '头层牛皮 · 触感柔润细腻 · 透气耐用 · 环保工艺' },
]
</script>
