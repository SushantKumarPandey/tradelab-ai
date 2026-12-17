import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import DashboardView from '../views/DashboardView.vue'
import AgentView from '../views/AgentView.vue'
import IntroView from '../views/IntroView.vue'
export default createRouter({history:createWebHistory(),routes:[{path:'/',component:DashboardView},{path:'/intro',component:IntroView},{path:'/login',component:LoginView},{path:'/agent',component:AgentView}]})
