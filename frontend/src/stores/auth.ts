import { defineStore } from 'pinia'
import { api } from '../services/api'
export const useAuth=defineStore('auth',{state:()=>({token:localStorage.getItem('token')||''}),actions:{async login(email:string,password:string){const d=await api('/auth/login',{method:'POST',body:JSON.stringify({email,password})});this.token=d.access_token;localStorage.setItem('token',d.access_token)}}})
