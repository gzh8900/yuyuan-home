<template>
  <div class="factory-page">
    <div class="page-header">
      <h1>工厂实力</h1>
      <p>FACTORY — 源头工厂 · 拒绝中间商 · 品质直达</p>
    </div>

    <!-- 数据概览 -->
    <section class="section" style="padding-top:48px;padding-bottom:48px;">
      <div class="stat-grid">
        <div class="stat-item"><div class="stat-number">50000㎡</div><div class="stat-label">智能化生产基地</div></div>
        <div class="stat-item"><div class="stat-number">300+</div><div class="stat-label">专业技术工匠</div></div>
        <div class="stat-item"><div class="stat-number">50+</div><div class="stat-label">国家专利认证</div></div>
        <div class="stat-item"><div class="stat-number">ISO9001</div><div class="stat-label">质量管理体系认证</div></div>
      </div>
    </section>

    <!-- 关于工厂 -->
    <section class="section" style="padding-top:0;">
      <div class="col-2">
        <div style="background:var(--gray-50);padding:48px;border:1px solid var(--border);">
          <h3 style="font-size:1.4rem;font-weight:600;color:var(--black);letter-spacing:2px;margin-bottom:20px;">三十年匠心传承</h3>
          <p style="color:var(--gray-500);margin-bottom:14px;line-height:2;font-size:0.92rem;">
            御源家居拥有 50000 平方米现代化生产基地，引进了德国豪迈、意大利比雅斯等国际一流数控加工设备。从开料、封边、打孔到包装，全流程智能化管理，确保每一件产品都达到出口级品质标准。
          </p>
          <p style="color:var(--gray-500);margin-bottom:14px;line-height:2;font-size:0.92rem;">
            我们坚持"源头工厂直供"模式，杜绝中间商加价，将成本优势直接让利给客户。300 余名经验丰富的工匠师傅，平均工龄超过 15 年，匠心打磨每一处细节。
          </p>
          <p style="color:var(--gray-500);line-height:2;font-size:0.92rem;">
            2024 年全面升级了环保涂装车间，采用水性漆涂装工艺，VOC 排放远低于国家标准。同时引进了光伏发电系统，年减碳排量 200 吨，践行绿色制造。
          </p>
        </div>
        <div style="border:1px solid var(--border);padding:48px;text-align:center;align-self:start;">
          <div style="font-size:6rem;margin-bottom:16px;">🏭</div>
          <p style="color:var(--gray-500);font-size:0.85rem;letter-spacing:2px;">现代化标准厂房 · 参观预约热线 400-888-6666</p>
        </div>
      </div>
    </section>

    <!-- 生产设备 -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
      <div style="max-width:1400px;margin:0 auto;">
        <h2 class="section-title">核心生产设备</h2>
        <div class="divider"></div>
        <p class="section-subtitle">德国、意大利进口尖端设备，加工精度达 0.1mm</p>
        <table class="data-table">
          <thead>
            <tr><th>设备</th><th>品牌产地</th><th>型号</th><th>加工精度</th><th>产能</th></tr>
          </thead>
          <tbody>
            <tr v-for="e in equipments" :key="e.name">
              <td style="font-weight:600;color:var(--black);">{{ e.name }}</td>
              <td>{{ e.brand }}</td>
              <td>{{ e.model }}</td>
              <td>{{ e.precision }}</td>
              <td>{{ e.capacity }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- 品控流程 -->
    <section class="section">
      <h2 class="section-title">品质管控</h2>
      <div class="divider"></div>
      <p class="section-subtitle">从原材料到成品出厂，六道严格质检关卡</p>
      <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:0;border:1px solid var(--border);">
        <div v-for="(q,i) in quality" :key="q" style="background:var(--white);padding:32px 16px;text-align:center;border-right:1px solid var(--border);">
          <div style="font-size:1.8rem;font-weight:700;color:var(--gold);margin-bottom:8px;">QC{{ i+1 }}</div>
          <div style="font-size:0.82rem;color:var(--black);letter-spacing:1px;">{{ q }}</div>
        </div>
      </div>
    </section>

    <!-- 资质认证 -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
      <div style="max-width:1400px;margin:0 auto;text-align:center;">
        <h2 class="section-title">资质认证</h2>
        <div class="divider"></div>
        <p class="section-subtitle">国际权威认证，品质值得全球信赖</p>
        <div style="display:flex;gap:0;justify-content:center;flex-wrap:wrap;border:1px solid var(--border);">
          <div v-for="c in certs" :key="c" style="padding:28px 40px;background:var(--white);border-right:1px solid var(--border);font-size:0.85rem;letter-spacing:2px;color:var(--black);">
            {{ c }}
          </div>
        </div>
      </div>
    </section>

    <!-- 工厂参观 -->
    <section class="section" style="text-align:center;">
      <h2 class="section-title">欢迎参观工厂</h2>
      <div class="divider"></div>
      <p style="color:var(--gray-500);margin-bottom:32px;font-size:0.95rem;">我们欢迎客户实地考察工厂，亲眼见证每一件家具的诞生过程</p>
      <div class="col-3" style="max-width:900px;margin:0 auto;">
        <div>
          <div style="font-size:2.4rem;margin-bottom:8px;">📍</div>
          <h3 style="font-size:0.95rem;font-weight:600;color:var(--black);letter-spacing:1px;margin-bottom:4px;">工厂地址</h3>
          <p style="color:var(--gray-500);font-size:0.85rem;">广东省佛山市顺德区<br>乐从镇家具大道 168 号</p>
        </div>
        <div>
          <div style="font-size:2.4rem;margin-bottom:8px;">📞</div>
          <h3 style="font-size:0.95rem;font-weight:600;color:var(--black);letter-spacing:1px;margin-bottom:4px;">预约热线</h3>
          <p style="color:var(--gray-500);font-size:0.85rem;">400-888-6666<br>138-8888-6666</p>
        </div>
        <div>
          <div style="font-size:2.4rem;margin-bottom:8px;">🕐</div>
          <h3 style="font-size:0.95rem;font-weight:600;color:var(--black);letter-spacing:1px;margin-bottom:4px;">参观时间</h3>
          <p style="color:var(--gray-500);font-size:0.85rem;">周一至周六 9:00-18:00<br>周日需提前预约</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
const equipments = [
  { name: 'CNC 数控加工中心', brand: '德国 HOMAG 豪迈', model: 'BHX 550', precision: '±0.1mm', capacity: '200 件/天' },
  { name: '电子开料锯', brand: '意大利 BIESSE 比雅斯', model: 'Rover A 1550', precision: '±0.15mm', capacity: '40 件/小时' },
  { name: '全自动封边机', brand: '德国 WEEKE 威霸', model: 'PUR 308', precision: '无缝工艺', capacity: '150 件/天' },
  { name: '砂光打磨线', brand: '意大利 SCM', model: 'Sandya 20', precision: '≤0.05mm', capacity: '500㎡/天' },
  { name: '数控钻孔中心', brand: '德国 HOMAG', model: 'Drilltec 740', precision: '±0.2mm', capacity: '300 件/天' },
  { name: 'UV 辊涂生产线', brand: '中国 南兴装备', model: 'NX-UV2800', precision: '涂层均匀', capacity: '800㎡/天' },
]
const quality = ['来料检验', '开料精度', '封边检测', '组装检验', '表面处理', '出厂终检']
const certs = ['ISO 9001:2025', '中国环保十环认证', 'FSC 森林认证', 'CE 出口认证', 'SGS 检测报告', 'BIFMA 认证']
</script>
