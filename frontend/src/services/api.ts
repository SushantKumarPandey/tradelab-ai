const BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'
export async function api(path:string, options:RequestInit={}){
  const token=localStorage.getItem('token')
  const res=await fetch(BASE+path,{...options,headers:{'Content-Type':'application/json',...(token?{Authorization:`Bearer ${token}`}:{})}})
  if(!res.ok) throw new Error(await res.text())
  return res.json()
}
