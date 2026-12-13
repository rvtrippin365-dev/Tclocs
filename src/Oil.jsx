import {ArrowUpRight,BookOpen,ChevronDown,Droplet} from 'lucide-react'
import {ext,nameFor} from './data'
import {oilData} from './oilData'

function Guidance(){
  return <p className="oil-guidance">Match the engine, year and market to your bike. Check the manual for temperature limits and alternative grades.</p>
}
function Recommendation({bike,year,inspection=false}){
  const {scope,grade,spec,note,reason,ref,url,other}=oilData(bike,year)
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
export function OilPanel({bike,year,inspection=false}){
  if(!bike||!oilData(bike,year))return null
  return <details key={bike.id} open className={'oil-panel'+(inspection?' panel inspect-oil':'')}>
    <summary><Droplet size={19}/>Engine oil<ChevronDown size={17}/></summary>
    <Recommendation bike={bike} year={year} inspection={inspection}/>
    <Guidance/>
  </details>
}
