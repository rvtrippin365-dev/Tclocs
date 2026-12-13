import {useState,useEffect} from 'react'
import {readLocal,storeLocal} from './data'
import {blankInspection,recordBike,saveRecord,validLog} from './inspection'

const key='inspectionLog.v1'
function load(){
  const log=validLog(readLocal(key,{}))
  const active=log.records.find(r=>r.id===log.current)
  if(active?.bikeId&&!recordBike(active))log.current=null
  return log
}
export function useInspectionLog(){
  const [log,setLog]=useState(load)
  const [idle,setIdle]=useState(blankInspection)
  const [storageError,setStorageError]=useState(false)
  useEffect(()=>{
    function sync(event) {
      if(event.key==='tclocs.'+key&&!storageError){
        setLog(load())
      }
    }
    window.addEventListener('storage',sync)
    return ()=>window.removeEventListener('storage',sync)
  },[storageError])
  const stored=log.records.find(r=>r.id===log.current)
  const record=stored||idle
  function commit(next){
    setLog(next)
    setStorageError(!storeLocal(key,next))
  }
  function update(value){
    if(!stored) value={...value,started:Date.now(),updated:Date.now()}
    commit(saveRecord(log,value))
  }
  function select(id){
    commit({...log,current:id})
  }
  function start(bikeId=null,label='',resume=false){
    const previous=resume && log.records.find(item=>!item.completed && item.bikeId===bikeId && item.label===label)
    if(previous) select(previous.id)
    else commit(saveRecord(log,blankInspection(bikeId,label,record.unit)))
  }
  function remove(id){
    const records=log.records.filter(item=>item.id!==id)
    if(record.id===id)setIdle(blankInspection())
    commit({current:record.id===id?null:log.current,records})
  }
  return {record,records:log.records,storageError,stored:!!stored,update,start,select,remove}
}
