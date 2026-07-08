<template>
  <div class="contact-page">
    <div class="page-header">
      <h1>联系我们</h1>
      <p>CONTACT — 期待与您合作，共创品质空间</p>
    </div>

    <section class="section" style="padding-top:60px;">
      <div class="contact-wrap">
        <!-- 左侧联系方式 -->
        <div class="contact-side">
          <h3>联系方式</h3>
          <div class="info-item">
            <div class="info-icon">📍</div>
            <div>
              <label>工厂地址</label>
              <span>广东省佛山市顺德区乐从镇家具大道 168 号</span>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">📞</div>
            <div>
              <label>全国服务热线</label>
              <span>400-888-6666</span>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">📱</div>
            <div>
              <label>手机 / 微信</label>
              <span>138-8888-6666</span>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">✉️</div>
            <div>
              <label>电子邮箱</label>
              <span>info@yuyuan-home.com</span>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">🌐</div>
            <div>
              <label>官方网站</label>
              <span>www.yuyuan-home.com</span>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">🕐</div>
            <div>
              <label>工作时间</label>
              <span>周一至周六 9:00 - 18:00<br>周日及节假日可预约参观</span>
            </div>
          </div>

          <div style="margin-top:40px;padding-top:32px;border-top:1px solid var(--border);">
            <p style="font-size:0.85rem;color:var(--gray-500);line-height:1.8;">
              <strong style="color:var(--black);">咨询专线：</strong>400-888-6666<br>
              <strong style="color:var(--black);">合作邮箱：</strong>partner@yuyuan-home.com<br>
              <strong style="color:var(--black);">售后支持：</strong>service@yuyuan-home.com
            </p>
          </div>
        </div>

        <!-- 右侧表单：8 个字段 -->
        <div class="contact-form-wrap">
          <h3>在线询价 / 合作咨询</h3>
          <p class="form-hint">请填写以下信息，我们将在 2 小时内与您联系，提供专属报价方案</p>

          <form action="/api/contact/" method="POST" target="submit-frame" onsubmit="return onSubmitForm(this)">
            <div class="form-row">
              <div class="form-group">
                <label>联系人 *</label>
                <input name="contact" v-model="form.contact" placeholder="您的姓名" required />
              </div>
              <div class="form-group">
                <label>联系电话 *</label>
                <input name="phone" v-model="form.phone" placeholder="手机号或座机" required />
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>公司 / 品牌</label>
                <input name="company" v-model="form.company" placeholder="公司名称或品牌" />
              </div>
              <div class="form-group">
                <label>项目类型 *</label>
                <select name="projectType" v-model="form.projectType" required>
                  <option value="">请选择</option>
                  <option>住宅全屋定制</option>
                  <option>别墅整装</option>
                  <option>酒店工程</option>
                  <option>商业空间</option>
                  <option>办公家具</option>
                  <option>餐饮空间</option>
                  <option>批量采购</option>
                  <option>加盟合作</option>
                  <option>其他</option>
                </select>
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>预计数量</label>
                <select name="quantity" v-model="form.quantity">
                  <option value="">请选择</option>
                  <option>1-5 件</option>
                  <option>6-20 件</option>
                  <option>21-100 件</option>
                  <option>100 件以上</option>
                </select>
              </div>
              <div class="form-group">
                <label>交付城市 *</label>
                <input name="city" v-model="form.city" placeholder="如：广东深圳" required />
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>预算区间</label>
                <select name="budget" v-model="form.budget">
                  <option value="">请选择</option>
                  <option>1 万以下</option>
                  <option>1-3 万</option>
                  <option>3-5 万</option>
                  <option>5-10 万</option>
                  <option>10-20 万</option>
                  <option>20-50 万</option>
                  <option>50 万以上</option>
                </select>
              </div>
              <div class="form-group">
                <label>需求说明</label>
                <input name="needs" v-model="form.needs" placeholder="简略描述需求" />
              </div>
            </div>

            <div class="form-full">
              <div class="form-group">
                <label>需求详细说明</label>
                <textarea name="remark" v-model="form.remark" rows="4" placeholder="请详细描述您的项目需求（风格偏好、空间尺寸、特殊工艺要求、期望交付时间等）"></textarea>
              </div>
            </div>

            <div style="margin-top:24px;">
              <button type="submit" class="btn btn-gold" style="width:100%;justify-content:center;padding:16px;font-size:0.9rem;">
                提交询价 · 获取方案
              </button>
            </div>
          </form><iframe name="submit-frame" style="display:none"></iframe>

          <div v-if="submitted" style="margin-top:20px;padding:20px;background:var(--gray-50);border:1px solid var(--border);text-align:center;">
            <div style="font-size:1.4rem;margin-bottom:6px;">✓</div>
            <p style="color:var(--black);font-weight:600;letter-spacing:1px;">感谢您的咨询！</p>
            <p style="color:var(--gray-500);font-size:0.85rem;">我们将在 2 小时内与您取得联系，请保持电话畅通。</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 地图 -->
    <section style="border-top:1px solid var(--border);padding:60px 24px;text-align:center;">
      <div style="background:var(--gray-50);border:1px solid var(--border);padding:48px;max-width:1100px;margin:0 auto;">
        <div style="font-size:2rem;margin-bottom:12px;">🗺️</div>
        <h3 style="font-size:1.1rem;font-weight:600;color:var(--black);letter-spacing:2px;margin-bottom:8px;">欢迎莅临工厂实地考察</h3>
        <p style="color:var(--gray-500);font-size:0.9rem;letter-spacing:1px;">广东省佛山市顺德区乐从镇家具大道 168 号 · 御源家居产业园</p>
        <p style="color:var(--gray-500);font-size:0.82rem;margin-top:8px;">导航搜索"御源家居产业园"即可直达 · 距广州南站仅 20 分钟车程</p>
      </div>
    </section>

    <!-- FAQ -->
    <section class="section-full" style="background:var(--gray-50);border-top:1px solid var(--border);">
      <div style="max-width:900px;margin:0 auto;">
        <h2 class="section-title">常见问题</h2>
        <div class="divider"></div>
        <div v-for="(faq,i) in faqs" :key="i" style="border-bottom:1px solid var(--border);padding:20px 0;">
          <div @click="toggle(i)" style="cursor:pointer;display:flex;justify-content:space-between;align-items:center;">
            <span style="font-weight:500;color:var(--black);font-size:0.95rem;letter-spacing:1px;">{{ faq.q }}</span>
            <span style="font-size:1.2rem;color:var(--gold);transition:var(--transition);" :style="{ transform: openIndex === i ? 'rotate(45deg)' : 'rotate(0)' }">+</span>
          </div>
          <div v-show="openIndex === i" style="padding-top:12px;color:var(--gray-500);font-size:0.88rem;line-height:1.8;">
            {{ faq.a }}
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'

const form = reactive({
  contact: '',
  phone: '',
  company: '',
  projectType: '',
  quantity: '',
  city: '',
  budget: '',
  needs: '',
  remark: '',
})

const submitting = ref(false)
const submitted = ref(false)

const submitForm = async () => {
  submitting.value = true
  try {
    const res = await fetch('/api/contact/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...form })
    })
    if (!res.ok) throw new Error('提交失败')
    submitted.value = true
    window.scrollTo({ top: 0, behavior: 'smooth' })
  } catch (e) {
    alert('提交失败，请稍后重试')
  } finally {
    submitting.value = false
  }
}

const openIndex = ref(-1)
const toggle = (i) => { openIndex.value = openIndex.value === i ? -1 : i }

const faqs = [
  { q: '定制家具需要多长时间？', a: '从确认设计方案到生产交付，一般周期为 30-60 天，具体视项目复杂程度而定。简易定制（如单个柜体）约 15-20 天，全屋定制约 45-60 天，大型工程需根据实际情况评估。' },
  { q: '是否提供免费上门量尺和设计？', a: '是的！我们为所有客户提供免费上门量尺和初步设计方案服务。在您提交询价后，我们的设计师会与您预约时间上门勘测，并出具 2-3 套方案供参考。' },
  { q: '起订量是多少？能否只定制一件？', a: '常规产品 1 件起订，定制类产品同样支持单件定制。工程类项目无最低起订量限制，欢迎中小批量采购。' },
  { q: '产品质保期多久？', a: '柜体类产品质保 10 年，五金配件终身免费维修。出现任何质量问题，我们将在 48 小时内安排售后人员上门处理。' },
  { q: '是否支持全国配送和安装？', a: '支持全国配送！我们与多家专业物流公司合作，确保家具安全送达。一二线城市提供上门安装服务，偏远地区可安排师傅上门或提供详细的安装指导。' },
  { q: '能否参观工厂？', a: '非常欢迎！我们建议客户在确认合作前实地参观工厂，亲眼见证生产流程和品质管控。请拨打 400-888-6666 提前预约，我们将安排专人接待讲解。' },
]
</script>
