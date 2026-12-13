import {useRef,useState} from 'react'
import {ScanButton,VinScanner} from './VinScanner'
import {ArrowDown,ArrowUp,ArrowUpDown,Bookmark,ClipboardCheck,ChevronLeft,ChevronRight,ChevronsUpDown,Download,Motorbike,SearchX,X} from 'lucide-react'
import {Logo,Save,SearchBox,Select} from './ui'
import {bikes,exportOil,exportModels,exportTyres,makes,modelFor,nameFor,perPage,yearLabel} from './data'
import {tyreOptions} from './tyreData'
import {TyreList} from './Tyres'
import {oilOptions} from './oilData'
import {BikeFilters} from './BikeFilters'
import {OilList} from './Oil'
import {Droplet,Gauge} from 'lucide-react'

function Hero({savedView,filters,patch,scan}){
  const box=<SearchBox value={filters.query} update={query=>patch({query})}>{!savedView&&<ScanButton onClick={scan}/>}</SearchBox>
  if(savedView) return <div className="saved-intro">
    <div><h1>Saved motorcycles</h1><p>Your bookmarks are stored in this browser.</p></div>{box}
  </div>
  return <section className="hero" aria-label="Motorcycle directory">
    <div className="hero-text">
      <div className="eyebrow"><i/>{bikes.length} models<b/>{makes.length} makes</div>
      <h1>Motorcycle directory</h1>
      <p>Check tyres and engine oil, or start a pre-ride inspection.</p>
      {box}
    </div>
  </section>
}

const coverageFilters={
  oil:{icon:Droplet,label:'Filter by oil grade',all:'All oil grades',options:oilOptions},
  tyres:{icon:Gauge,label:'Filter by tyre data',all:'All tyre data',options:tyreOptions}
}

function Toolbar({filters:f,rows,patch,reset,filtered,savedView,saved}){
  const coverage=coverageFilters[f.mode]
  const switchMode=mode=>{if(f.mode!==mode)patch({mode,coverage:''})}
  const exportRows=f.mode==='oil'?exportOil:f.mode==='tyres'?exportTyres:exportModels
  const exportLabel=f.mode==='oil'?'Export engine oil specifications as CSV':f.mode==='tyres'?'Export tyre specifications as CSV':'Export results as CSV'
  return <div className="toolbar" data-mode={f.mode}>
    <div className="results-title">
      <h2 className="sr-only">{filtered?'Results':savedView?'Saved models':'All models'}</h2>
      <div className="directory-mode" role="group" aria-label="Directory view">
        <button aria-pressed={f.mode==='directory'} onClick={()=>switchMode('directory')}><Motorbike size={18}/>Bikes</button>
        <button aria-pressed={f.mode==='tyres'} onClick={()=>switchMode('tyres')}><Gauge size={17}/>Tyres</button>
        <button aria-pressed={f.mode==='oil'} onClick={()=>switchMode('oil')}><Droplet size={16}/>Oil</button>
      </div>
      <span className="counter" aria-live="polite" aria-atomic="true">{rows.length}<span className="sr-only"> models</span></span>
      {filtered && <button className="reset" onClick={reset}><X size={14}/>Clear filters</button>}
    </div>
    <div className="controls">
      <BikeFilters filters={f} patch={patch} saved={savedView?saved:null}/>
      {coverage&&<Select icon={coverage.icon} label={coverage.label} className="coverage-select" value={f.coverage}
        shown={coverage.options[f.coverage]||coverage.all} onChange={value=>patch({coverage:value})}>
        <option value="">{coverage.all}</option>
        {Object.entries(coverage.options).map(([k,text])=><option value={k} key={k}>{text}</option>)}
      </Select>}
      <span className="select mobile-sort">
        <ArrowUpDown size={17}/><select aria-label="Sort models" value={f.sort+','+f.direction}
          onChange={e=>{const [sort,dir]=e.target.value.split(',');patch({sort,direction:Number(dir)})}}>
          {[['make','Make'],['name','Model'],['edition','Edition']].flatMap(([key,label])=>[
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

function ModelTable({filters:f,rows,patch,open,inspect,saved,onSave}){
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
    <caption className="sr-only">Motorcycles by make, model and edition</caption>
    <thead><tr>
      {sortHeading('make','Make')}
      {sortHeading('name','Model')}
      {sortHeading('edition','Manual edition')}
      <th scope="col">Pre-ride check</th>
      <th scope="col"><span className="sr-only">Actions</span></th>
    </tr></thead>
    <tbody>{rows.map(b=>{
      const click=()=>open(b)
      return <tr key={b.id} onClick={click}>
        <td className="make"><div><Logo make={b.make}/><span>{b.make}</span></div></td>
        <td className="model">
          <button className="model-button" aria-label={'View '+nameFor(b)+' details'} onClick={e=>{e.stopPropagation();click()}}>
            <span className="model-text"><strong>{modelFor(b)}</strong><small><span>{b.make} · </span>{yearLabel(b)}</small></span>
          </button>
        </td>
        <td className="edition">{b.edition||<span aria-label="No edition specified">—</span>}</td>
        <td className="inspect-cell">
          <button className="row-inspect" aria-label={'Inspect '+nameFor(b)} onClick={e=>{e.stopPropagation();inspect(b)}}>
            <ClipboardCheck size={16}/>Inspect
          </button>
        </td>
        <td className="actions"><div><Save bike={b} saved={saved} onSave={onSave}/><ChevronRight className="chev" size={18}/></div></td>
      </tr>
    })}</tbody>
  </table>
}

export function Directory({savedView,saved,onSave,filters,patch,reset,allRows,open,go,inspect}){
  const top=useRef(null)
  const [scanning,setScanning]=useState(false)
  function selectScanned(bike){
    setScanning(false)
    patch({make:bike.make,model:modelFor(bike),year:bike.referenceYears.length===1?String(bike.referenceYears[0]):'',query:'',coverage:''})
    open(bike)
  }
  const paged=Math.max(1,Math.min(filters.page,Math.ceil(allRows.length/perPage)))
  const rows=allRows.slice((paged-1)*perPage,paged*perPage)
  const filtered=filters.make || filters.model || filters.year || filters.coverage || filters.query.trim()
  const emptySaved=savedView && !saved.length
  function toPage(page){
    patch({page})
    if(top.current.getBoundingClientRect().top < 0)top.current.scrollIntoView({block:'start'})
  }
  return <>
    <Hero savedView={savedView} filters={filters} patch={patch} scan={()=>setScanning(true)}/>
    {scanning&&<VinScanner choose={selectScanned} close={()=>setScanning(false)}/>}
    <section className="directory" ref={top} aria-label="Motorcycle list">
      {!emptySaved && <Toolbar {...{filters,patch,reset,filtered,savedView,saved}} rows={allRows}/>}
      {rows.length?<div className="panel table-wrap">
        {filters.mode==='oil'?<OilList {...{rows,open,saved,onSave}}/>:filters.mode==='tyres'?<TyreList {...{rows,open,saved,onSave}}/>:<ModelTable {...{filters,rows,patch,open,inspect,saved,onSave}}/>}
        <Pagination count={allRows.length} current={paged} go={toPage}/>
      </div>:<div className="empty panel">
        {emptySaved?<><Bookmark size={30}/><h2>No saved motorcycles yet</h2>
          <p>Select the bookmark beside a motorcycle to save it here.</p>
          <button className="primary" onClick={()=>go('directory',true)}>Browse directory</button></>:
          <><SearchX size={32}/><h2>No matching models</h2><p>Try another make, model or year, or clear your filters.</p>
            <button className="primary" onClick={reset}>Clear all filters</button></>}
      </div>}
    </section>
  </>
}
