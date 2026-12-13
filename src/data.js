import data from '../assets/data.json'
import {matchOil,oilCSV} from './oilData'
import {matchTyres,tyreCSV} from './tyreData'
export const {bikes}=data
// IDs are stable across directory changes, including deletions.
export const bikesById=new Map(bikes.map(b=>[b.id,b]))
export const fmt = x => x.toLocaleString('en-GB')
export const makes = [...new Set(bikes.map(b=>b.make))].sort((a,b)=>a.localeCompare(b,'en'))
export const types = [...new Set(bikes.map(b=>b.type))].sort((a,b)=>a.localeCompare(b,'en'))
export const isDirect = b => !['Model manual page','Model search','Manual download listing'].includes(b.type)
export const linkAction = b => isDirect(b)?'Open manual':b.type==='Model search'?'Search for manual':b.type==='Model manual page'?'Open model page':'View downloads'
export const baseFilter = {make:'',model:'',year:'',type:'',query:'',sort:'make',direction:1,page:1,mode:'directory',coverage:''}
export const perPage = 20
export const ext={target:'_blank',rel:'noopener noreferrer'}
export const normalise=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'')
export const nameFor=b=>b.make+' '+b.model
// The two ZX-6R handbook entries share a model and differ by year.
export const modelFor=b=>b.model.replace(/ · (?:19|20)\d{2}$/,'')
export const yearLabel=b=>{
  const years=b.referenceYears
  if(!years.length)return 'Undated'
  const label=years.length===1?String(years[0]):years[0]+'–'+years.at(-1)
  return label+(b.yearBasis==='handbook'?' handbook':'')
}
export function yearOptions(rows){
  const years=[...new Set(rows.flatMap(b=>b.referenceYears))].sort((a,b)=>b-a).map(String)
  if(rows.some(b=>!b.referenceYears.length))years.push('undated')
  return years
}
const index=new Map(bikes.map(b=>[b.id,{
  model:normalise(b.model),
  fullName:normalise(nameFor(b))
}]))

const compare = new Intl.Collator('en', {numeric:true}).compare
export function getResults(filters, saved) {
  const {make,model,year,type,query,sort,direction}=filters
  const terms = query.split(/\s+/).map(normalise).filter(Boolean)
  const needle = normalise(query)
  let results = bikes.filter(b=> {
    if ((saved && !saved.includes(b.id)) || (make && make!==b.make)) return false
    if(model && modelFor(b)!==model)return false
    if(year && (year==='undated'?b.referenceYears.length>0:!b.referenceYears.includes(Number(year))))return false
    if(type && !(type==='direct'?isDirect(b):type===b.type)) return false
    if(filters.mode==='oil' && !matchOil(b,filters.coverage))return false
    if(filters.mode==='tyres' && !matchTyres(b,filters.coverage)) return false
    return true
  })
  if (needle) {
    // Prefer an exact model match, for example R 1200 R before R 1200 RT.
    const exact=results.filter(b=>{
      const {model,fullName}=index.get(b.id)
      return needle===model || needle===fullName
    })
    if(exact.length && /[a-z]/.test(needle) && /[0-9]/.test(needle)) results=exact
    else {
      const compact=results.filter(b=>index.get(b.id).fullName.includes(needle))
      results=compact.length?compact:results.filter(b=>terms.every(term=>index.get(b.id).fullName.includes(term)))
    }
  }
  const key = sort==='name' ? 'model' : ['edition','source','type'].includes(sort) ? sort : 'make'
  return results.sort((a,b)=>{
    if(filters.mode==='tyres'){
      const available=Number(matchTyres(b,'any'))-Number(matchTyres(a,'any'))
      if(available)return available
    }
    const diff = compare(a[key],b[key]) || compare(a.make,b.make) || compare(a.model,b.model)
    return diff*direction
  })
}
export function readLocal(key, fallback) {
  try { return JSON.parse(localStorage.getItem('tclocs.'+key))??fallback }
  catch { return fallback }
}
export function storeLocal(key,value) {
  try { localStorage.setItem('tclocs.'+key,JSON.stringify(value)); return true }
  catch { return false }
}
export function readSaved(){
  const list=readLocal('saved',[])
  if(!Array.isArray(list))return []
  const active=list.filter(id=>bikesById.has(id))
  if(active.length!==list.length)storeLocal('saved',active)
  return active
}
export function downloadCSV(rows,filename) {
  const escape = cell => {
    const safe = typeof cell==='string' && /^[\s]*[=+\-@]/.test(cell) ? "'"+cell : String(cell??'')
    return '"'+safe.replaceAll('"','""')+'"'
  }
  const content = rows.map(row=>row.map(escape).join(',')).join('\r\n')
  const url = URL.createObjectURL(new Blob(['\ufeff',content],{type:'text/csv;charset=utf-8'}))
  const a=document.createElement('a')
  a.href=url
  a.download=filename+'.csv'
  a.click()
  setTimeout(()=>URL.revokeObjectURL(url),2000)
}
export function exportModels(rows) {
  downloadCSV([
    ['Make','Model / family','Reference year','Link type','Manual model / edition','Manual source','Link URL','Manual library'],
    ...rows.map(b=>[b.make,b.model,yearLabel(b),b.type,b.edition,b.source,b.url,b.library])
  ],'TCLOCS-models')
}
export const exportOil=rows=>downloadCSV(oilCSV(rows),'TCLOCS-engine-oil')
export const exportTyres=rows=>downloadCSV(tyreCSV(rows),'TCLOCS-tyres')
