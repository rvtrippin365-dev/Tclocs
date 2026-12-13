import {ArrowUpRight,BookOpen,ChevronDown,ChevronRight,Droplet} from 'lucide-react'
import {ext,modelFor,nameFor,yearLabel} from './data'
import {oilData} from './oilData'
import {Logo,Save} from './ui'

function Guidance(){
  return <p className="oil-guidance">Match the engine, year and market to your bike. Check the manual for temperature limits and alternative grades.</p>
}
function Recommendation({bike,inspection=false}){
  const {scope,grade,spec,note,reason,ref,url,other}=oilData(bike)
  return <div className="oil-info">
    <div className="oil-reading">
      <strong className={'oil-grade'+(!grade?' no-grade':'')}>{grade||'Grade unverified'}</strong>
      {spec&&<span>{spec}</span>}
    </div>
    <p className="oil-scope"><span>Applies to</span> {scope}</p>
    {note&&<p className="oil-note">{note}</p>}
    {reason&&<p className="oil-reason">{reason}</p>}
    <div className="oil-sources">{[{ref,url},other].filter(Boolean).map(source=>inspection?
      <a key={source.url} className="oil-source" href={source.url} {...ext} aria-label={'Engine oil source for '+nameFor(bike)+', '+(source.ref||'manual')}>
        <BookOpen size={15}/><span>{source.ref||'Check the manual'}</span><ArrowUpRight size={15}/>
      </a>:<span className="reference-pages" key={source.url}>{source.ref}</span>
    )}</div>
  </div>
}
export function OilPanel({bike,inspection=false}){
  if(!bike)return null
  return <details key={bike.id} open className={'oil-panel'+(inspection?' panel inspect-oil':'')}>
    <summary><Droplet size={19}/>Engine oil<ChevronDown size={17}/></summary>
    <Recommendation bike={bike} inspection={inspection}/>
    <Guidance/>
  </details>
}
export function OilList({rows,open,saved,onSave}){
  return <section className="oil-list" aria-label="Engine oil specifications">
    <Guidance/>
    {rows.map(b=><article className="oil-entry" key={b.id}>
      <div className="oil-id">
        <button className="oil-name" onClick={()=>open(b)} aria-label={'View '+nameFor(b)+' details'}>
          <Logo make={b.make}/><span>{b.make} · {yearLabel(b)}<strong>{modelFor(b)}</strong></span><ChevronRight size={16}/>
        </button>
        <Save bike={b} saved={saved} onSave={onSave}/>
      </div>
      <Recommendation bike={b}/>
    </article>)}
  </section>
}
