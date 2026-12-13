import {useRef,useState} from 'react'
import {ScanButton,VinScanner} from './VinScanner'
import {ArrowDown,ArrowUp,ArrowUpDown,ClipboardCheck,ChevronLeft,ChevronRight,ChevronsUpDown,Motorbike,SearchX,X} from 'lucide-react'
import {Logo,SearchBox} from './ui'
import {bikes,makes,modelFor,nameFor,perPage,yearLabel} from './data'
import {BikeFilters} from './BikeFilters'

function Hero({filters,patch,scan}){
  return <section className="hero" aria-label="Motorcycle directory">
    <div className="hero-text">
      <div className="eyebrow"><i/>{bikes.length} models<b/>{makes.length} makes</div>
      <h1>Motorcycle directory</h1>
      <p>Find your bike and start a pre-ride inspection.</p>
      <SearchBox value={filters.query} update={query=>patch({query})}><ScanButton onClick={scan}/></SearchBox>
    </div>
  </section>
}

function Toolbar({filters:f,rows,patch,reset,filtered}){
  return <div className="toolbar">
    <div className="results-title">
      <h2><Motorbike size={22}/>Bikes</h2>
      <span className="counter" aria-live="polite" aria-atomic="true">{rows.length}<span className="sr-only"> models</span></span>
      {filtered && <button className="reset" onClick={reset}><X size={14}/>Clear filters</button>}
    </div>
    <div className="controls">
      <BikeFilters filters={f} patch={patch}/>
      <span className="select mobile-sort">
        <ArrowUpDown size={17}/><select aria-label="Sort models" value={f.sort+','+f.direction}
          onChange={e=>{const [sort,dir]=e.target.value.split(',');patch({sort,direction:Number(dir)})}}>
          {[['make','Make'],['name','Model'],['edition','Edition']].flatMap(([key,label])=>[
            <option key={key+'asc'} value={key+',1'}>{label} A–Z</option>,
            <option key={key+'desc'} value={key+',-1'}>{label} Z–A</option>
          ])}
        </select>
      </span>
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

function ModelTable({filters:f,rows,patch,open,inspect}){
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
      <th aria-hidden="true"/>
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
        <td className="row-chevron" aria-hidden="true"><ChevronRight size={18}/></td>
      </tr>
    })}</tbody>
  </table>
}

export function Directory({filters,patch,reset,allRows,open,inspect}){
  const top=useRef(null)
  const [scanning,setScanning]=useState(false)
  function selectScanned(bike){
    setScanning(false)
    patch({make:bike.make,model:modelFor(bike),year:bike.referenceYears.length===1?String(bike.referenceYears[0]):'',query:''})
    open(bike)
  }
  const paged=Math.max(1,Math.min(filters.page,Math.ceil(allRows.length/perPage)))
  const rows=allRows.slice((paged-1)*perPage,paged*perPage)
  const filtered=filters.make || filters.model || filters.year || filters.query.trim()
  function toPage(page){
    patch({page})
    if(top.current.getBoundingClientRect().top < 0)top.current.scrollIntoView({block:'start'})
  }
  return <>
    <Hero filters={filters} patch={patch} scan={()=>setScanning(true)}/>
    {scanning&&<VinScanner choose={selectScanned} close={()=>setScanning(false)}/>}
    <section className="directory" ref={top} aria-label="Motorcycle list">
      <Toolbar {...{filters,patch,reset,filtered}} rows={allRows}/>
      {rows.length?<div className="panel table-wrap">
        <ModelTable {...{filters,rows,patch,open,inspect}}/>
        <Pagination count={allRows.length} current={paged} go={toPage}/>
      </div>:<div className="empty panel">
        <SearchX size={32}/><h2>No matching models</h2><p>Try another make, model or year, or clear your filters.</p>
        <button className="primary" onClick={reset}>Clear all filters</button>
      </div>}
    </section>
  </>
}
