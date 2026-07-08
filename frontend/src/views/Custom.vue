<template>
  <div class="custom-page">
    <div class="page-header">
      <h1>高端定制</h1>
      <p>CUSTOMIZATION — 您的私属家居设计方案</p>
    </div>

    <!-- 定制介绍 -->
    <section class="section">
      <div class="intro-text">
        <p>御源家居高端定制服务，为追求品质生活的您提供一站式家居解决方案。从空间设计、选材打样到生产安装，全程资深设计师一对一跟进，确保每一个细节都完美呈现您的审美与品位。</p>
      </div>
      <div class="col-3">
        <div v-for="a in advantages" :key="a.title">
          <div style="font-size:2.4rem;margin-bottom:8px;">{{ a.icon }}</div>
          <h3 style="font-size:1rem;font-weight:600;color:var(--black);letter-spacing:1px;margin-bottom:4px;">{{ a.title }}</h3>
          <p style="color:var(--gray-500);font-size:0.85rem;">{{ a.desc }}</p>
        </div>
      </div>
    </section>

    <!-- 定制全流程 -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
      <div style="max-width:1400px;margin:0 auto;">
        <h2 class="section-title">定制全流程</h2>
        <div class="divider"></div>
        <p class="section-subtitle">六步完成您的专属家居定制，全程透明可追溯</p>
        <div class="process">
          <div class="process-item" v-for="(s,i) in process" :key="s.title">
            <div class="process-num">0{{ i+1 }}</div>
            <div class="process-content">
              <h3>{{ s.title }}</h3>
              <p>{{ s.desc }}</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 可选材质 -->
    <section class="section">
      <h2 class="section-title">精选材质</h2>
      <div class="divider"></div>
      <p class="section-subtitle">全球严选顶级原材料，从源头把控品质</p>
      <div class="col-3">
        <div v-for="m in materials" :key="m.name">
          <div style="font-size:2.4rem;margin-bottom:8px;">{{ m.emoji }}</div>
          <h3 style="font-size:1rem;font-weight:600;color:var(--black);letter-spacing:1px;margin-bottom:2px;">{{ m.name }}</h3>
          <div style="font-size:0.72rem;color:var(--gold);letter-spacing:2px;margin-bottom:4px;">{{ m.origin }}</div>
          <p style="color:var(--gray-500);font-size:0.85rem;">{{ m.desc }}</p>
        </div>
      </div>
    </section>

    <!-- 定制案例 -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
      <div style="max-width:1400px;margin:0 auto;">
        <h2 class="section-title">定制案例</h2>
        <div class="divider"></div>
        <p class="section-subtitle">部分近期完成的定制项目，涵盖住宅、别墅、酒店、商业空间</p>
        <div class="card-grid">
          <div class="card" v-for="c in cases" :key="c.title">
            <div class="card-img" :style="{ background: c.bg }">{{ c.emoji }}</div>
            <div class="card-body">
              <div class="tag">{{ c.tag }} · {{ c.area }}</div>
              <h3>{{ c.title }}</h3>
              <p>{{ c.desc }}</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 定制计价参考 -->
    <section class="section">
      <h2 class="section-title">定制计价参考</h2>
      <div class="divider"></div>
      <p class="section-subtitle">以下为常见空间定制参考价位，最终报价以实际设计方案为准</p>
      <table class="data-table">
        <thead>
          <tr><th>空间</th><th>包含项目</th><th>经济型</th><th>标准型</th><th>尊享型</th></tr>
        </thead>
        <tbody>
          <tr v-for="p in pricing" :key="p.room">
            <td style="font-weight:600;color:var(--black);">{{ p.room }}</td>
            <td>{{ p.items }}</td>
            <td>{{ p.economy }}</td>
            <td style="font-weight:600;">{{ p.standard }}</td>
            <td>{{ p.premium }}</td>
          </tr>
        </tbody>
      </table>
      <p style="text-align:center;color:var(--gray-500);font-size:0.8rem;margin-top:16px;">* 以上价格为参考区间，实际价格根据材质、尺寸、工艺等因素浮动</p>
    </section>
  </div>
</template>

<script setup>
const advantages = [
  { icon: '🏭', title: '前店后厂', desc: '源头工厂直供，去掉中间环节，相同品质价格省 30%' },
  { icon: '🎨', title: '原创设计', desc: '自有设计团队，每年 200+ 新款，拒绝大众化撞款' },
  { icon: '✅', title: '终身质保', desc: '柜体 10 年质保，五金终身维护，售后无忧' },
]
const process = [
  { title: '需求沟通', desc: '客户经理一对一了解您的风格偏好、户型尺寸、功能需求和预算范围，建立专属需求档案。' },
  { title: '量尺勘测', desc: '资深设计师免费上门量尺，精确记录每个空间的尺寸、梁柱位置、电路分布等细节信息。' },
  { title: '方案设计', desc: '出具 3D 效果图、CAD 施工图、物料清单，提供 2-3 套方案供客户比选，直至满意。' },
  { title: '选材打样', desc: '精选全球优质原材，提供材质样板、色板、五金样品供客户确认，确保所见即所得。' },
  { title: '匠心制作', desc: '三十年经验的工匠师傅精工细作，层层质检把关，每件产品赋予唯一溯源码。' },
  { title: '配送安装', desc: '专业物流团队配送上门，安装师傅现场组装调试，售后回访 + 终身维护服务。' },
]
const materials = [
  { emoji: '🌳', origin: '北美进口', name: '黑胡桃木', desc: 'FAS 级 · 纹理优美 · 稳定性极佳 · 家具木材中的"黑金"' },
  { emoji: '🪵', origin: '非洲进口', name: '乌金木', desc: '百年成材 · 金丝纹理 · 硬度高 · 耐磨耐腐蚀' },
  { emoji: '🌲', origin: '北美进口', name: '红橡木', desc: '坚硬耐磨 · 山形纹理 · 性价比之选' },
  { emoji: '🪨', origin: '意大利进口', name: '天然岩板', desc: '耐 1200°C 高温 · 零渗透 · 食品级 · 环保健康' },
  { emoji: '💎', origin: '意大利进口', name: '天然大理石', desc: '取材名矿 · 独有无二纹理 · 奢华质感' },
  { emoji: '🐂', origin: '意大利进口', name: '纳帕真皮', desc: '头层牛皮 · 触感柔润 · 透气耐用 · 环保工艺' },
]
const cases = [
  { emoji: '🏠', bg: '#f8f6f4', tag: '大平层', area: '深圳·南山', title: '现代极简全屋定制', desc: '黑胡桃木+岩板 · 全屋柜体+护墙板 · 120 天交付' },
  { emoji: '🏡', bg: '#f5f2ed', tag: '别墅', area: '广州·从化', title: '新中式别墅整装', desc: '乌金木全屋定制 · 茶台+书房+卧室 · 180 天交付' },
  { emoji: '🏨', bg: '#f4f0ea', tag: '酒店', area: '三亚·海棠湾', title: '度假酒店客房家具', desc: '300 间客房 · 全套家具定制 · 工程配套' },
]
const pricing = [
  { room: '客厅', items: '电视柜+茶几+沙发+边几', economy: '1.5-3 万', standard: '3-6 万', premium: '6-12 万' },
  { room: '餐厅', items: '餐桌+餐椅+餐边柜', economy: '0.8-1.5 万', standard: '1.5-3 万', premium: '3-6 万' },
  { room: '主卧', items: '床+衣柜+床头柜+梳妆台', economy: '1.5-3 万', standard: '3-5 万', premium: '5-10 万' },
  { room: '书房', items: '书桌+书柜+椅子+榻', economy: '1-2 万', standard: '2-4 万', premium: '4-8 万' },
  { room: '茶室', items: '茶台+茶椅+博古架+储物柜', economy: '1-2 万', standard: '2-4 万', premium: '4-8 万' },
  { room: '全屋', items: '客厅+餐厅+3 卧+书房', economy: '8-15 万', standard: '15-25 万', premium: '25-50 万' },
]
</script>
