import {checklist} from './checklist'
import {bikesById,downloadCSV,nameFor,normalise} from './data'

export const items=checklist.flatMap(section=>section.items)
export const endStep=checklist.length
export const resultLabel={pass:'Pass',issue:'Issue',na:'N/A'}

export function blankInspection(bikeId=null,label='',unit='mi'){
  const timestamp=Date.now()
  return {
    id:globalThis.crypto?.randomUUID?.()||timestamp.toString(36)+Math.random().toString(36).slice(2),
    bikeId,label,started:timestamp,updated:timestamp,completed:null,step:0,answers:{},notes:{},summary:'',mileage:'',unit
  }
}
export function recordBike(record){
  return bikesById.get(record.bikeId) || null
}
export function recordName(record){
  const bike=recordBike(record)
  return bike?nameFor(bike):record.label||(record.bikeId?'Removed model #'+record.bikeId:'My motorcycle')
}
export function counts(answers,list=items){
  const progress={pass:0,issue:0,na:0,done:0,remaining:list.length}
  for(const item of list){
    const value=answers[item.id]
    if(value==='pass'||value==='issue'||(value==='na'&&item.optional)){
      progress[value]++
      progress.done++
      progress.remaining--
    }
  }
  return progress
}
export function amended(record,changes,now=Date.now()){
  if(record.completed) return record
  return {...record,...changes,updated:now}
}
export function answer(record,item,choice){
  if(!Object.hasOwn(resultLabel,choice) || (choice==='na'&&!item.optional)) return record
  const answers={...record.answers}
  if(answers[item.id]===choice) delete answers[item.id]
  else answers[item.id]=choice
  return amended(record,{answers})
}
export function finish(record,now=Date.now()){
  return counts(record.answers).remaining?record:amended(record,{completed:now,step:endStep},now)
}
export function saveRecord(log,record){
  return {current:record.id,records:[record,...log.records.filter(r=>r.id!==record.id)]}
}
export function validLog(log){
  if(!Array.isArray(log?.records)) return {records:[],current:null}
  const records=log.records.filter(r=>r&&typeof r.id==='string'&&r.answers&&r.notes&&Number.isFinite(r.updated)&&r.step>=0&&r.step<=endStep)
  return {records,current:log.current}
}
export function exportInspection(record){
  const name=recordName(record)
  const status=record.completed?'Completed':'Draft'
  const when=new Date(record.completed||record.updated)
  downloadCSV([
    ['Motorcycle','Status','Started (UTC)','Completed (UTC)','Odometer','Units','Section','Check','Result','Item notes','Inspection notes'],
    ...checklist.flatMap(section=>section.items.map(item=>[
      name,status,new Date(record.started).toISOString(),record.completed?when.toISOString():'',
      record.mileage,record.mileage?record.unit:'',section.title,item.title,resultLabel[record.answers[item.id]]||'Unchecked',record.notes[item.id]||'',record.summary
    ]))
  ],'TCLOCS-inspection-'+(normalise(name)||'bike')+'-'+when.toISOString().slice(0,16).replace(/:/g,'-'))
}
