import {useState} from 'react'
import {ArrowUpRight,BookOpen,ChevronDown,Search,Wrench,X} from 'lucide-react'
import {ext,nameFor,normalise} from './data'
import {Select} from './ui'
import {needsMaintenanceYear,torqueData,torqueSource} from './torqueData'
import './torques.css'

function Fasteners({data,bike,inspection}){
  const [query,setQuery]=useState('')
  const terms=query.toLowerCase().trim().split(/\s+/).map(normalise)
  const matches=data.rows.filter(row=>{
    const target=normalise(row.part+' '+(row.note||''))
    return terms.every(term=>target.includes(term))
  })
  return <>
    {data.rows.length>6&&<div className="torque-search">
      <Search size={16}/>
      <input value={query} onChange={e=>setQuery(e.target.value)} aria-label="Find a fastener" placeholder="Find a fastener" autoComplete="off"/>
      {query&&<button type="button" className="icon-button" onClick={()=>setQuery('')} aria-label="Clear fastener search"><X size={16}/></button>}
    </div>}
    {!matches.length&&<p className="torque-missing" role="status">No matching fasteners. Check the service manual for your bike.</p>}
    <dl className="torque-list">
      {matches.map(row=><div className="torque-row" key={row.part}>
        <dt>{row.part}</dt>
        <dd className="torque-value">{row.nm} N·m</dd>
        {row.note&&<dd className="torque-note">{row.note}</dd>}
        <dd className="torque-ref">
          {inspection?<a href={torqueSource(data,row)} {...ext} aria-label={nameFor(bike)+' · '+row.part+' · '+row.ref}>
            <BookOpen size={14}/>{row.ref}<ArrowUpRight size={14}/>
          </a>:row.ref}
        </dd>
      </div>)}
    </dl>
  </>
}

export function TorquePanel({bike,year='',onYear,inspection=false}){
  const pickYear=needsMaintenanceYear(bike)
  const data=torqueData(bike,year)
  if(!data&&!pickYear)return null
  return <>
    {pickYear&&<div className="torque-year">
      <span>Maintenance figures</span>
      <Select label="Model year for maintenance" value={year} shown={year||'Choose model year'} onChange={onYear}>
        <option value="">Choose model year</option>
        {bike.referenceYears.map(y=><option key={y} value={y}>{y}</option>)}
      </Select>
    </div>}
    <details className={'torque-panel'+(inspection?' panel inspect-torque':'')} key={bike.id}>
      <summary><Wrench size={18}/>Tightening torques<ChevronDown size={17}/></summary>
      <div className="torque-body">
        {!data?<p>Choose the model year above to see the matching handbook and maintenance figures.</p>:<>
          {data.kind==='variant'&&<strong className="torque-limit">Specific variant only</strong>}
          <p className="torque-scope"><span>Applies to</span> {data.scope}</p>
          {data.note&&<p className="torque-context">{data.note}</p>}
          <p className="torque-guide">Match the year, variant and fastener. Follow the full manual for thread preparation, replacement parts, tightening order and any unlisted fasteners.</p>
          <Fasteners key={year} data={data} bike={bike} inspection={inspection}/>
        </>}
      </div>
    </details>
  </>
}
