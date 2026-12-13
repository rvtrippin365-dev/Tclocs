import {useState} from 'react'
import {ScanButton,VinScanner} from './VinScanner'
import {ArrowRight, Bookmark, Check, ChevronRight, Clock3, ClipboardList, Download, Motorbike, Plus, Search, Trash2, X} from 'lucide-react'
import {Logo,Modal} from './ui'
import {BikeFilters} from './BikeFilters'
import {baseFilter,getResults,modelFor,yearLabel} from './data'
import {counts,exportInspection,items,recordBike,recordName} from './inspection'

const formatTime = new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short',year:'numeric',hour:'2-digit',minute:'2-digit'})
export function BikePicker({saved,record,creating,records,choose,close}){
  const [q,setQ]=useState('')
  const [scanning,setScanning]=useState(false)
  const [filters,setFilters]=useState(baseFilter)
  const patch=values=>setFilters(old=>({...old,...values}))
  const narrowed=!!(filters.make||filters.model||filters.year)
  const filtered=getResults({...filters,query:q},null)
  const pinned=filtered.filter(b=>saved.includes(b.id))
  const other=pinned.length?filtered.filter(b=>!saved.includes(b.id)):filtered
  const used=new Map()
  for(const entry of records){
    if(!entry.bikeId && !entry.label) continue
    if(entry.bikeId && (!recordBike(entry)||saved.includes(entry.bikeId))) continue
    if(!used.has(entry.bikeId||entry.label)) used.set(entry.bikeId||entry.label,entry)
  }
  const recent=[...used.values()].slice(0,4)
  const switching=!creating&&(record.bikeId||record.label)&&(counts(record.answers).done||Object.keys(record.notes).length||record.mileage||record.summary)
  function submitSearch(event){
    if(event.key!=='Enter'||event.nativeEvent.isComposing)return
    event.preventDefault()
    if(filtered.length===1) choose(filtered[0].id,'')
    else if(!filtered.length&&q.trim()) choose(null,q.trim())
  }
  function bikeRow(b,label=''){
    return <button key={b?.id||label} className="picker-row" onClick={()=>choose(b?.id||null,label)}>
      {b?<Logo make={b.make}/>:<Motorbike size={22}/>}
      <span>{b?<>{b.make} {modelFor(b)}<small>{yearLabel(b)}</small></>:label}</span>
      {b&&saved.includes(b.id)&&<Bookmark size={15} fill="currentColor"/>}
      {!creating&&(b?record.bikeId===b.id:label===record.label)?<Check size={17}/>:<ChevronRight size={16}/>}
    </button>
  }
  if(scanning)return <VinScanner context="inspection" choose={b=>choose(b.id,'')} close={()=>setScanning(false)}/>
  return <Modal close={close} title={creating?'New inspection':'Choose motorcycle'}>
    <div className="drawer-body picker">
      <p>{switching?'Choosing another bike keeps this draft in History. You’ll start or resume a separate checklist for that bike.':
        creating?'Start a fresh checklist. Your earlier inspections will stay in History.':'Select a model or type a name for your own motorcycle.'}</p>
      <div className="picker-search">
        <Search size={18}/>
        <input aria-label="Search motorcycles or enter a name" placeholder="Search or name a bike" maxLength={90}
          value={q} onChange={e=>setQ(e.target.value)} onKeyDown={submitSearch}/>
        {q&&<button className="icon-button" aria-label="Clear motorcycle search" onClick={()=>setQ('')}><X size={16}/></button>}
        {!q&&<ScanButton onClick={()=>setScanning(true)}/>}
      </div>
      <BikeFilters filters={{...filters,query:q}} patch={patch}/>
      {narrowed&&<button className="reset picker-reset" onClick={()=>setFilters(baseFilter)}><X size={14}/>Clear filters</button>}
      <div className="picker-list">
        {!!pinned.length&&<><h3>Saved motorcycles</h3>{pinned.map(b=>bikeRow(b))}</>}
        {!q&&!narrowed&&!!recent.length&&<><h3>Recently inspected</h3>{recent.map(r=>bikeRow(recordBike(r),r.label))}</>}
        {filtered.length===0&&<p>No matching models in the directory.</p>}
        {(q.trim()||creating)&&<button className="picker-row custom-bike" onClick={()=>choose(null,q.trim()||'My motorcycle')}>
          <Plus size={18}/><span>{q.trim()?'Use “'+q.trim()+'” as a custom bike':'Continue as “My motorcycle”'}</span><ArrowRight size={16}/>
        </button>}
        {!!other.length&&<><h3>{q.trim()||narrowed?'Matching models':'Motorcycle directory'}</h3>{other.map(b=>bikeRow(b))}</>}
      </div>
    </div>
  </Modal>
}

export function InspectionHistory({records,onSelect,remove,close}){
  const [confirm,setConfirm]=useState(null)
  return <Modal title="Inspection history" close={close}>
    <div className="drawer-body journal">
      <p>Drafts and completed inspections stay in this browser. Download a CSV to keep a separate copy.</p>
      {!records.length&&<div className="empty"><ClipboardList size={34}/><h2>No inspections yet</h2>
        <p>Your draft will appear here when you choose a motorcycle or record your first check.</p>
        <button className="primary" onClick={close}>Go to checklist</button></div>}
      {records.map(r=>{
        const stats=counts(r.answers)
        const bike=recordBike(r)
        const time=formatTime.format(r.completed||r.updated)
        return <article key={r.id} className="journal-card">
          <button className="journal-name" onClick={()=>onSelect(r.id)}>
            {bike?<Logo make={bike.make}/>:<Motorbike size={26}/>}
            <span><strong>{recordName(r)}</strong><small>{time}{r.mileage?' · '+r.mileage+' '+r.unit:''}</small></span>
            <ChevronRight size={17}/>
          </button>
          <div className="journal-line">
            <span className="draft-label">{r.completed?<><Check size={14}/>Completed</>:<><Clock3 size={14}/>Draft · {stats.done}/{items.length}</>}</span>
            {stats.issue>0&&<b className="issue-label">{stats.issue} {stats.issue===1?'issue':'issues'}</b>}
            <div>
              <button className="icon-button" title="Download CSV" aria-label={'Download inspection for '+recordName(r)} onClick={()=>exportInspection(r)}><Download size={16}/></button>
              <button className="icon-button" title="Delete inspection" aria-label={'Delete inspection for '+recordName(r)} onClick={()=>setConfirm(r.id)}><Trash2 size={16}/></button>
            </div>
          </div>
          {confirm===r.id&&<div className="confirm-delete">
            <p>Delete this {r.completed?'inspection':'draft'} and all its notes?</p>
            <button className="outline" onClick={()=>setConfirm(null)}>Cancel</button>
            <button className="primary" onClick={()=>{remove(r.id);setConfirm(null)}}>Delete</button>
          </div>}
        </article>
      })}
    </div>
  </Modal>
}
