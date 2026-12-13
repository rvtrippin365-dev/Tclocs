import oils from './oil.json'

export const oilData=bike=>oils[bike.id]
const viscosity=entry=>entry.grade?.match(/\b\d{1,2}W-\d{2}\b/g)||[]
const entries=Object.values(oils)
const grades=[...new Set(entries.flatMap(viscosity))].sort(new Intl.Collator('en',{numeric:true}).compare)
export const oilOptions=Object.fromEntries(grades.map(grade=>[grade,'SAE '+grade]))
if(entries.some(entry=>!entry.grade))oilOptions.missing='Grade unverified'
export function matchOil(bike,filter){
  if(!filter)return true
  const entry=oilData(bike)
  return filter==='missing'?!entry.grade:viscosity(entry).includes(filter)
}
export function oilCSV(rows){
  return [
    ['Make','Model / family','Applies to','Engine oil viscosity','Oil specification','Conditions and notes','Unverified information','Manual reference','Source URL','Additional reference','Additional URL'],
    ...rows.map(b=>{
      const {scope,grade,spec,note,reason,ref,url,other}=oilData(b)
      return [b.make,b.model,scope,grade,spec,note,reason,ref,url,other?.ref,other?.url]
    })
  ]
}
