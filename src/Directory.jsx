import {useRef} from 'react'
import {ArrowDown,ArrowUp,ArrowUpDown,ArrowUpRight,BookOpen,Bookmark,ChevronLeft,ChevronRight,ChevronsUpDown,Download,Search,SearchX,SlidersHorizontal,X} from 'lucide-react'
import {Logo,Save,SearchBox,Select} from './ui'
import {bikes,exportOil,exportModels,exportTyres,ext,linkAction,makes,nameFor,perPage,types} from './data'
import {tyreOptions} from './tyreData'
import {TyreList} from './Tyres'
import {oilOptions} from './oilData'
import {OilList} from './Oil'
import {Droplet,Gauge} from 'lucide-react'

function Hero({savedView,filters,patch}){
  const box=<SearchBox value={filters.query} update={query=>patch({query})}/>
  if(savedView) return <div className="saved-intro">
    <div><h1>Saved motorcycles</h1><p>Your bookmarks are stored in this browser.</p></div>{box}
  </div>
  return <section className="hero" aria-label="Motorcycle directory">
    <div className="hero-text">
      <div className="eyebrow"><i/>500 cc+<b/>{bikes.length} models<b/>{makes.length} makes</div>
      <h1>Motorcycle directory</h1>
      <p>Find manuals, check tyres and engine oil, or start a pre-ride inspection.</p>
      {box}
    </div>
  </section>
}

function Toolbar({filters:f,rows,patch,reset,filtered,savedView}){
  const switchMode=mode=>{if(f.mode!==mode)patch({mode,type:'',coverage:''})}
  const exportRows=f.mode==='oil'?exportOil:f.mode==='tyres'?exportTyres:exportModels
  const exportLabel=f.mode==='oil'?'Export engine oil specifications as CSV':f.mode==='tyres'?'Export tyre specifications as CSV':'Export results as CSV'
  return <div className="toolbar">
    <div className="results-title">
      <h2 className="sr-only">{filtered?'Results':savedView?'Saved models':'All models'}</h2>
      <div className="directory-mode" role="group" aria-label="Directory view">
        <button aria-pressed={f.mode==='directory'} onClick={()=>switchMode('directory')}><BookOpen size={16}/>Manuals</button>
        <button aria-pressed={f.mode==='tyres'} onClick={()=>switchMode('tyres')}><Gauge size={17}/>Tyres</button>
        <button aria-pressed={f.mode==='oil'} onClick={()=>switchMode('oil')}><Droplet size={16}/>Oil</button>
      </div>
      <span className="counter" aria-live="polite" aria-atomic="true">{rows.length}<span className="sr-only"> models</span></span>
      {filtered && <button className="reset" onClick={reset}><X size={14}/>Clear filters</button>}
    </div>
    <div className="controls">
      <Select icon={SlidersHorizontal} label="Filter by make" value={f.make} shown={f.make||'All makes'} onChange={make=>patch({make})}>
        <option value="">All makes</option>{makes.map(m=><option key={m}>{m}</option>)}
      </Select>
      {f.mode==='oil'?<Select icon={Droplet} label="Filter by oil grade" className="manual-select" value={f.coverage}
        shown={oilOptions[f.coverage]||'All oil grades'} onChange={coverage=>patch({coverage})}>
        <option value="">All oil grades</option>
        {Object.entries(oilOptions).map(([k,text])=><option value={k} key={k}>{text}</option>)}
      </Select>:f.mode==='tyres'?<Select icon={Gauge} label="Filter by tyre data" className="manual-select" value={f.coverage}
        shown={tyreOptions[f.coverage]||'All tyre data'} onChange={coverage=>patch({coverage})}>
        <option value="">All tyre data</option>
        {Object.entries(tyreOptions).map(([k,text])=><option value={k} key={k}>{text}</option>)}
      </Select>:<Select icon={BookOpen} label="Filter by manual type" className="manual-select" value={f.type}
        shown={f.type==='direct'?'Direct manuals':f.type||<><em>All manual types</em><b>Manuals</b></>} onChange={type=>patch({type})}>
        <option value="">All manual types</option>
        <option value="direct">All direct manuals</option>
        {types.map(t=><option key={t}>{t}</option>)}
      </Select>}
      <span className="select mobile-sort">
        <ArrowUpDown size={17}/><select aria-label="Sort models" value={f.sort+','+f.direction}
          onChange={e=>{const [sort,dir]=e.target.value.split(',');patch({sort,direction:Number(dir)})}}>
          {[['make','Make'],['name','Model'],['edition','Edition'],['source','Source'],['type','Manual type']].flatMap(([key,label])=>[
            <option key={key+'asc'} value={key+',1'}>{label} A–Z</option>,
            <option key={key+'desc'} value={key+',-1'}>{label} Z–A</option>
          ])}
        </select>
      </span>
      <span className="separator"/>
      <button className="outline export" title={exportLabel} aria-label={exportLabel}
        disabled={!rows.length} onClick={()=>exportRows(rows)}><Download size={17}/><span>Export</span></button>
    </div>
  </div>
}

function Pagination({current,count,go}){
  const pages=Math.ceil(count/perPage)
  if(!count) return null
  return <div className="pagination">
    <span>Showing <b>{1+(current-1)*perPage}–{Math.min(count,current*perPage)}</b> of <b>{count}</b> {count===1?'model':'models'}</span>
    {pages>1 && <nav aria-label="Result pages">
      <button aria-label="Previous page" disabled={current===1} onClick={()=>go(current-1)}><ChevronLeft size={16}/></button>
      {Array.from({length:pages},(_,i)=>i+1).map(n=>{
        const min=Math.min(Math.max(current-1,2),pages-3)
        const max=Math.max(Math.min(current+1,pages-1),4)
        if(n!==1 && n!==pages && (n<min || n>max)) return n===min-1||n===max+1?<span key={n}>…</span>:null
        return <button key={n} aria-current={current===n?'page':undefined} onClick={()=>go(n)}>{n}</button>
      })}
      <button aria-label="Next page" disabled={current>=pages} onClick={()=>go(current+1)}><ChevronRight size={16}/></button>
    </nav>}
  </div>
}

function ModelTable({filters:f,rows,patch,open,saved,onSave}){
  function sortHeading(key,label) {
    const active=key===f.sort
    const SortIcon=active?f.direction===1?ArrowUp:ArrowDown:ChevronsUpDown
    return <th scope="col" aria-sort={active?f.direction===1?'ascending':'descending':undefined}>
      <button className="sort" onClick={()=>patch({sort:key,direction:active?-f.direction:1})}>
        {label}<SortIcon className={active?'active-order':''} size={14} strokeWidth={2.2}/>
      </button>
    </th>
  }
  return <table className="models">
    <caption className="sr-only">Motorcycle manuals by make, model, edition and source</caption>
    <thead><tr>
      {sortHeading('make','Make')}
      {sortHeading('name','Model')}
      {sortHeading('edition','Manual edition')}
      {sortHeading('source','Source')}
      {sortHeading('type','Manual link')}
      <th scope="col"><span className="sr-only">Actions</span></th>
    </tr></thead>
    <tbody>{rows.map(b=>{
      const click=()=>open(b)
      return <tr key={b.id} onClick={click}>
        <td className="make"><div><Logo make={b.make}/><span>{b.make}</span></div></td>
        <td className="model">
          <button className="model-button" aria-label={'View '+nameFor(b)+' details'} onClick={e=>{e.stopPropagation();click()}}>
            <span className="model-text"><strong>{b.model}</strong><span>{b.make}</span></span>
          </button>
        </td>
        <td className="edition">{b.edition||<span aria-label="No edition specified">—</span>}</td>
        <td className="source">{b.source}</td>
        <td className="manual">
          <a href={b.url} {...ext} title={[b.edition,b.source].filter(Boolean).join(' · ')} aria-label={linkAction(b)+' for '+nameFor(b)+' via '+b.source}
              onClick={e=>e.stopPropagation()}>
            {b.type==='Model search'?<Search size={16}/>:<BookOpen size={16}/>}<span>{b.type}</span><ArrowUpRight size={15}/>
          </a>
        </td>
        <td className="actions"><div><Save bike={b} saved={saved} onSave={onSave}/><ChevronRight className="chev" size={18}/></div></td>
      </tr>
    })}</tbody>
  </table>
}

export function Directory({savedView,saved,onSave,filters,patch,reset,allRows,open,go}){
  const top=useRef(null)
  const paged=Math.max(1,Math.min(filters.page,Math.ceil(allRows.length/perPage)))
  const rows=allRows.slice((paged-1)*perPage,paged*perPage)
  const filtered=filters.make || filters.type || filters.coverage || filters.query.trim()
  const emptySaved=savedView && !saved.length
  function toPage(page){
    patch({page})
    if(top.current.getBoundingClientRect().top < 0)top.current.scrollIntoView({block:'start'})
  }
  return <>
    <Hero savedView={savedView} filters={filters} patch={patch}/>
    <section className="directory" ref={top} aria-label="Motorcycle list">
      {!emptySaved && <Toolbar {...{filters,patch,reset,filtered,savedView}} rows={allRows}/>}
      {rows.length?<div className="panel table-wrap">
        {filters.mode==='oil'?<OilList {...{rows,open,saved,onSave}}/>:filters.mode==='tyres'?<TyreList {...{rows,open,saved,onSave}}/>:<ModelTable {...{filters,rows,patch,open,saved,onSave}}/>}
        <Pagination count={allRows.length} current={paged} go={toPage}/>
      </div>:<div className="empty panel">
        {emptySaved?<><Bookmark size={30}/><h2>No saved motorcycles yet</h2>
          <p>Select the bookmark beside a motorcycle to save it here.</p>
          <button className="primary" onClick={()=>go('directory',true)}>Browse directory</button></>:
          <><SearchX size={32}/><h2>No matching models</h2><p>Try a different make or model, or clear your filters.</p>
            <button className="primary" onClick={reset}>Clear all filters</button></>}
      </div>}
    </section>
  </>
}
