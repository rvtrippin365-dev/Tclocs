import {useState} from 'react'
import {ScanButton,VinScanner} from './VinScanner'
import {ArrowRight, Check, ChevronRight, Plus, Search, X} from 'lucide-react'
import {Logo,Modal} from './ui'
import {BikeFilters} from './BikeFilters'
import {baseFilter,getResults,modelFor,yearLabel} from './data'
import {counts} from './inspection'

export function BikePicker({record,creating,choose,close}){
  const [q,setQ]=useState('')
  const [scanning,setScanning]=useState(false)
  const [filters,setFilters]=useState(baseFilter)
  const patch=values=>setFilters(old=>({...old,...values}))
  const narrowed=!!(filters.make||filters.model||filters.year)
  const filtered=getResults({...filters,query:q})
  const switching=!creating&&(record.bikeId||record.label)&&(counts(record.answers).done||Object.keys(record.notes).length||record.mileage||record.summary)
  function submitSearch(event){
    if(event.key!=='Enter'||event.nativeEvent.isComposing)return
    event.preventDefault()
    if(filtered.length===1) choose(filtered[0].id,'')
    else if(!filtered.length&&q.trim()) choose(null,q.trim())
  }
  if(scanning)return <VinScanner context="inspection" choose={b=>choose(b.id,'')} close={()=>setScanning(false)}/>
  return <Modal close={close} title={creating?'New inspection':'Choose motorcycle'}>
    <div className="drawer-body picker">
      <p>{switching?'Choose another motorcycle to start or resume its checklist.':
        creating?'Choose a motorcycle to start a fresh checklist.':'Select a model or type a name for your own motorcycle.'}</p>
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
        {filtered.length===0&&<p>No matching models in the directory.</p>}
        {(q.trim()||creating)&&<button className="picker-row custom-bike" onClick={()=>choose(null,q.trim()||'My motorcycle')}>
          <Plus size={18}/><span>{q.trim()?'Use “'+q.trim()+'” as a custom bike':'Continue as “My motorcycle”'}</span><ArrowRight size={16}/>
        </button>}
        {!!filtered.length&&<h3>{q.trim()||narrowed?'Matching models':'Motorcycle directory'}</h3>}
        {filtered.map(b=><button key={b.id} className="picker-row" onClick={()=>choose(b.id,'')}>
          <Logo make={b.make}/>
          <span>{b.make} {modelFor(b)}<small>{yearLabel(b)}</small></span>
          {!creating&&record.bikeId===b.id?<Check size={17}/>:<ChevronRight size={16}/>}
        </button>)}
      </div>
    </div>
  </Modal>
}
