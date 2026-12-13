import {useState} from 'react'
import {ArrowUpRight, BookOpen, Check, ChevronLeft, ChevronRight, ClipboardCheck, Copy, Download, FileArchive, FileSpreadsheet, Info, Library} from 'lucide-react'
import {checklistSource} from './checklist'
import {Logo,Modal,Save} from './ui'
import {TyrePanel} from './Tyres'
import {OilPanel} from './Oil'
import {exportOil,exportTyres,exportModels,ext,linkAction,modelFor,nameFor,yearLabel,bikes,makes,isDirect,getResults,baseFilter} from './data'
import logoSources from '../assets/logos-sources.json'

function Manual({bike}){
  const [copied,setCopied]=useState('')
  async function copy(){
    try {
      await navigator.clipboard.writeText(bike.url)
      setCopied('ok')
      setTimeout(()=>setCopied(''),1800)
    } catch {
      setCopied('manual')
    }
  }
  return <section className="manual-card">
    <div className="manual-heading"><BookOpen size={19}/><h3>{bike.type}</h3><span>{bike.source}</span></div>
    {bike.edition?<p>Model or edition <strong>{bike.edition}</strong></p>:<p>Find a manual for <strong>{nameFor(bike)}</strong> using a web search.</p>}
    <div className="manual-actions">
      <a className="primary" href={bike.url} {...ext}>{linkAction(bike)}<ArrowUpRight size={17}/></a>
      {bike.library && <a className="outline" href={bike.library} {...ext}><Library size={16}/>Manual library<ArrowUpRight size={15}/></a>}
      <button className="outline copy" title="Copy manual link" aria-label="Copy manual link" onClick={copy}>{copied==='ok'?<><Check size={16}/><span>Copied</span></>:<Copy size={16}/>}</button>
    </div>
    {copied==='manual' && <input readOnly aria-label="Copy this manual link" className="copy-input" autoFocus value={bike.url} onFocus={e=>e.target.select()}/>}
    <small><Info size={15}/>Check the model year, market, engine and trim before using a manual.</small>
  </section>
}
function ModelContent({bike,saved,onSave,inspect,mode}){
  return <div className="drawer-body">
    <div className="identity">
      <Logo make={bike.make}/>
      <div><div className="make-label">{bike.make} · {yearLabel(bike)}</div><h2>{modelFor(bike)}</h2></div>
      <Save withText {...{bike,saved,onSave}}/>
    </div>
    <button className="inspect-model" onClick={()=>inspect(bike)}>
      <ClipboardCheck size={19}/>Inspect this motorcycle<ChevronRight size={17}/>
    </button>
    {mode==='oil'&&<OilPanel bike={bike}/>}
    <TyrePanel bike={bike}/>
    {mode!=='oil'&&<OilPanel bike={bike}/>}
    <Manual bike={bike}/>
  </div>
}

export function Details({bike,mode,saved,onSave,close,nearby,browse,inspect}){
  const index=nearby.indexOf(bike)
  const controls=index===-1?null:<>
    <button className="icon-button" title="Previous model" aria-label="Previous model" disabled={index<=0} onClick={()=>browse(nearby[index-1])}><ChevronLeft size={20}/></button>
    <button className="icon-button" title="Next model" aria-label="Next model" disabled={index>=nearby.length-1} onClick={()=>browse(nearby[index+1])}><ChevronRight size={20}/></button>
    <i/>
  </>
  return <Modal title="Model details" close={close} actions={controls}>
    <ModelContent key={bike.id} {...{bike,mode,saved,onSave,inspect}}/>
  </Modal>
}

export function OfflineLink({className}){
  return location.protocol==='file:'?null:<a className={className} href="./index.html" download="TCLOCS.html"><Download size={16}/>Download offline app</a>
}

export function About({close}){
  const sourceURL=location.hostname==='rvtrippin365-dev.github.io'
    ?'https://github.com/rvtrippin365-dev/Tclocs/archive/refs/heads/main.zip'
    :'./TCLOCS-source.zip'
  const direct=bikes.filter(isDirect).length
  const lookups=bikes.filter(b=>b.type==='Model search').length
  return <Modal title="About TCLOCS" close={close}>
    <div className="drawer-body about-content">
      <h2>Motorcycle manuals</h2>
      <p>Browse {bikes.length} models from {makes.length} makes. Filter by make, model or year. Select a motorcycle to see its manual, tyre specifications and engine oil requirements.</p>
      <dl>
        <div><dt>Direct manual links</dt><dd>{direct}</dd></div>
        <div><dt>Model pages and download listings</dt><dd>{bikes.length-direct-lookups}</dd></div>
        {lookups>0&&<div><dt>Manual searches</dt><dd>{lookups}</dd></div>}
      </dl>
      <p>Year filters use the listed years for each model. A year marked “handbook” dates the reference and may differ from the model year. Check each manual’s year, market, engine and trim against your motorcycle.</p>
      <section className="sources">
        <h3>Tyre specifications</h3>
        <p>Open Tyres to see front and rear figures for the editions shown. Each table links to its source. Some handbooks give a wear indicator or cite local law without a measurement. A dash means no figure was verified for that wheel.</p>
        <p>Use the data filter to find incomplete records or download the tyre CSV to review all {bikes.length} entries. It includes the source, conditions and reason for any gaps.</p>
        <p>Choose the row matching your load and riding conditions. Check the pressure label on your bike and the correct handbook. If they disagree, ask your dealer before riding.</p>
      </section>
      <section className="sources">
        <h3>Engine oil</h3>
        <p>Open Oil to filter by the listed SAE viscosity grades. Each entry identifies the edition used, which may differ from the general manual link. Follow its quality standard, temperature limits and restrictions.</p>
        <p>Use these specifications for the engine only. Check the handbook separately for gearbox and final drive oils. The inspection shows the same reference under Oil and other fluids.</p>
      </section>
      <section className="sources">
        <h3>Pre-ride inspections</h3>
        <p>Inspections follow the Motorcycle Safety Foundation’s T-CLOCS framework. Use your motorcycle’s manual for the correct specifications and procedures. This checklist cannot certify that your motorcycle is safe to ride.</p>
        <p>Drafts and completed inspections are stored in this browser. Export a copy before clearing your browser data or changing devices.</p>
        <a href={checklistSource} {...ext}>T-CLOCS checklist (PDF) <ArrowUpRight size={16}/></a>
      </section>
      <section className="downloads">
        <h3>Downloads</h3>
        <p>The directory and inspections work offline. A downloaded copy starts with its own history. External manuals and libraries require an internet connection.</p>
        <div>
          <OfflineLink className="outline"/>
          <button className="outline" onClick={()=>exportModels(getResults(baseFilter,null))}><FileSpreadsheet size={16}/>Directory CSV</button>
          <button className="outline" onClick={()=>exportTyres(getResults(baseFilter,null))}><FileSpreadsheet size={16}/>Tyre data CSV</button>
          <button className="outline" onClick={()=>exportOil(getResults(baseFilter,null))}><FileSpreadsheet size={16}/>Engine oil CSV</button>
          {location.protocol!=='file:' && <a className="outline" href={sourceURL} download="TCLOCS-source.zip"><FileArchive size={16}/>App source</a>}
        </div>
      </section>
      <section className="sources">
        <details><summary>Manufacturer marks<ChevronRight size={16}/></summary>
          <p>Trademarks belong to their respective owners. Marks identify the motorcycle makes in this directory.</p>
          <div className="marks">
            {Object.entries(logoSources).map(([name,url])=><a key={name} {...ext} href={url}>{name}<ArrowUpRight size={13}/></a>)}
          </div>
        </details>
      </section>
    </div>
  </Modal>
}
