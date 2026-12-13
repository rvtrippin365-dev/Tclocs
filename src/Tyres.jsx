import {ArrowUpRight,BookOpen,ChevronDown,ChevronRight,Gauge,Info} from 'lucide-react'
import {ext,modelFor,nameFor,yearLabel} from './data'
import {Logo,Save} from './ui'
import {tyreData,tyreScope,tyreSource} from './tyreData'

function Reading({value}){
  const parts=value.match(/^(.+?) (\(.+\))$/)
  if(value==='—')return <span aria-label="Unverified">—</span>
  return parts?<>{parts[1]} <span className="other-unit">{parts[2]}</span></>:value
}
function Values({title,rows}){
  return <table className="tyre-table">
    <thead><tr>
      <th scope="col">{title}</th>
      <th scope="col">Front</th><th scope="col">Rear</th>
    </tr></thead>
    <tbody>{rows.map(([label,front,rear],index)=>
      <tr key={index}><th scope="row">{label}</th><td><Reading value={front}/></td><td><Reading value={rear}/></td></tr>
    )}</tbody>
  </table>
}
function Specification({bike,inspection=false}){
  const {p,t,wear,reason,note,ref}=tyreData(bike)
  if(!p&&!t&&!wear)return <div className="tyre-unavailable">
    <strong>Pressure and tread depth unverified</strong>
    <p>{reason}</p>
    {ref&&<Source bike={bike} inspection={inspection}/>}
  </div>
  return <div className="tyre-content">
    <div className="tyre-scope"><span>Applies to</span> {tyreScope(bike)}</div>
    {note&&<p className="tyre-note"><Info size={15}/>{note}</p>}
    {p?<Values title="Tyre pressure" rows={p}/>:<p className="tyre-none">Pressure unverified</p>}
    {t?<Values title="Tread depth" rows={t}/>:<div className="tyre-none">Tread depth <span>No verified figure</span></div>}
    {wear&&<p className="wear-advice">{wear}</p>}
    {reason&&reason!=='No numeric tread limit was verified.'&&reason!==note&&<p className="tyre-reason">{reason}</p>}
    <Source bike={bike} inspection={inspection}/>
  </div>
}
function Source({bike,inspection}){
  if(!inspection)return <p className="reference-pages">{tyreData(bike).ref}</p>
  return <a className="tyre-source" href={tyreSource(bike)} {...ext}><BookOpen size={15}/><span>{tyreData(bike).ref}</span><ArrowUpRight size={14}/></a>
}
function Caution(){
  return <p className="tyre-caution">Match the manual to your bike’s year, market and trim. Check pressures cold for your load. Follow local tread laws if stricter.</p>
}
export function TyrePanel({bike,inspection=false}){
  if(!bike)return null
  const {p,t,wear}=tyreData(bike)
  return <details key={bike.id} open={true} className={'tyre-panel'+(inspection?' panel inspect-tyres':'')}>
    <summary><Gauge size={19}/>Tyre specifications<ChevronDown size={17}/></summary>
    <Specification bike={bike} inspection={inspection}/>
    {(p||t||wear)?<Caution/>:<p className="tyre-caution">Check the matching handbook and the pressure label on the bike before riding.</p>}
  </details>
}
export function TyreList({rows,open,saved,onSave}){
  return <div className="tyre-list">
    <Caution/>
    {rows.map(b=><article className="tyre-entry" key={b.id}>
      <div className="tyre-id">
        <button className="tyre-name" onClick={()=>open(b)} aria-label={'View '+nameFor(b)+' details'}>
          <Logo make={b.make}/><span>{b.make} · {yearLabel(b)}<strong>{modelFor(b)}</strong></span><ChevronRight size={16}/>
        </button>
        <Save bike={b} saved={saved} onSave={onSave}/>
      </div>
      <Specification bike={b}/>
    </article>)}
  </div>
}
