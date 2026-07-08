import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Product from '../views/Product.vue'
import Factory from '../views/Factory.vue'
import Custom from '../views/Custom.vue'
import Contact from '../views/Contact.vue'

const routes = [
  { path: '/', name: 'Home', component: Home, meta: { title: '首页' } },
  { path: '/product', name: 'Product', component: Product, meta: { title: '产品中心' } },
  { path: '/factory', name: 'Factory', component: Factory, meta: { title: '工厂实力' } },
  { path: '/custom', name: 'Custom', component: Custom, meta: { title: '高端定制' } },
  { path: '/contact', name: 'Contact', component: Contact, meta: { title: '联系我们' } },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
