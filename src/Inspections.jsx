import {useRef,useState} from 'react'
import {ArrowLeft,ArrowRight,ArrowUpRight,BookOpen,Check,ChevronDown,ChevronRight,CircleCheck,ClipboardCheck,Clock3,Copy,Download,History,Library,MessageSquarePlus,Motorbike,Plus,TriangleAlert} from 'lucide-react'
import {checklist,checklistSource} from './checklist'
import {BikeDiagram} from './BikeDiagram'
import {OilPanel} from './Oil'
import {TyrePanel} from './Tyres'
import {Logo} from './ui'
import {ScanButton,VinScanner} from './VinScanner'
import {ext,linkAction,modelFor,yearLabel} from './data'
import {BikePicker,InspectionHistory} from './InspectionDialogs'
import {amended,answer,counts,endStep,exportInspection,finish,items,recordBike,recordName,resultLabel} from './inspection'

const date = new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'long',year:'numeric'})
const time = new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit'})
const issueText = n=>n===1?'1 issue':n+' issues'

function ManualLinks({bike}){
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
  return <div className="manual-links">
    <div className="manual-edition">
      <span>{bike.edition||bike.type}</span>
      <small>{bike.source}</small>
    </div>
    <div className="manual-actions">
      <a href={bike.url} {...ext} className="guide-link" title={bike.type}>
        <BookOpen size={16}/>{linkAction(bike)}<ArrowUpRight size={14}/>
      </a>
      {bike.library&&<a href={bike.library} {...ext} className="guide-link">
        <Library size={16}/>Manual library<ArrowUpRight size={14}/>
      </a>}
      <button className="icon-button copy" title="Copy manual link" aria-label="Copy manual link" onClick={copy}>
        {copied==='ok'?<Check size={17}/>:<Copy size={16}/>}
      </button>
      <span role="status" className="sr-only">{copied==='ok'?'Manual link copied':''}</span>
    </div>
    {copied==='manual'&&<input readOnly aria-label="Copy this manual link" className="copy-input" autoFocus value={bike.url} onFocus={e=>e.target.select()}/>}
  </div>
}

function BikeBar({record,patch,choose,scan}){
  const bike=recordBike(record)
  const selected=bike||record.label||record.bikeId
  const complete=!!record.completed
  const details=<>
    {bike?<Logo make={bike.make}/>:<Motorbike size={25}/>}
    <span>{bike?<>{bike.make} {modelFor(bike)}<small>{yearLabel(bike)}</small></>:selected||complete?recordName(record):'Choose motorcycle'}</span>
    {!complete&&<ChevronDown size={16}/>}
  </>
  return <div className="panel">
    <div className="bike-bar">
      {complete?<div className="chosen-bike">{details}</div>:
        <button className={selected?'chosen-bike':'chosen-bike choose-bike'} onClick={choose} aria-label={selected?'Change motorcycle, '+recordName(record):'Choose motorcycle'}>{details}</button>}
      {!complete&&!selected&&<ScanButton onClick={scan}/>}
      {!complete?<div className="mileage">
        <label htmlFor="odometer">Odometer</label>
        <div><input type="text" inputMode="decimal" placeholder="Optional" id="odometer" maxLength={10} value={record.mileage}
          onChange={e=>{const v=e.target.value.replace(',','.');if(/^(?:\d{1,8}(?:\.\d{0,1})?)?$/.test(v))patch({mileage:v})}}/>
          <select aria-label="Distance unit" value={record.unit} onChange={e=>patch({unit:e.target.value})}><option>mi</option><option>km</option></select>
        </div>
      </div>:record.mileage&&<span className="final-mileage">Odometer <strong>{record.mileage} {record.unit}</strong></span>}
    </div>
    {bike&&<ManualLinks key={bike.id} bike={bike}/>}
  </div>
}

function Steps({record,progress,jump}){
  const complete=!!record.completed
  return <aside className="panel inspection-steps">
    <div className="diagram-wrap">
      <div className="diagram-title"><i/>T-CLOCS</div>
      <div className="bike-art"><BikeDiagram section={record.step}/></div>
    </div>
    <div className="progress-block">
      <div><strong>{complete?'Completed':'Progress'}</strong>
        <span aria-live="polite">{progress.done} of {items.length} checks</span></div>
      <progress max={items.length} value={progress.done} aria-label="Overall inspection progress"/>
    </div>
    <nav className="steps-nav" aria-label="T-CLOCS sections">
      {checklist.map(({letter,title,items:list},index)=>{
        const stats=counts(record.answers,list)
        return <button key={title} title={title} aria-label={title+', '+stats.done+' of '+list.length+' checks'+(stats.issue?', '+issueText(stats.issue):'')}
          aria-current={record.step===index?'step':undefined} onClick={()=>jump(index)}
          className={'step-link'+(stats.issue?' has-issue':stats.remaining===0?' answered':'')}>
          <span className="step-badge">{letter}</span>
          <span className="step-name">{title}</span>
          <span className="step-status">{stats.issue?<TriangleAlert size={16}/>:stats.remaining?stats.done+'/'+list.length:<CircleCheck size={17}/>}</span>
        </button>
      })}
      <button aria-current={record.step===endStep?'step':undefined} className="step-link review-link" onClick={()=>jump(endStep)} aria-label={complete?'Inspection report':'Review inspection'} title={complete?'Inspection report':'Review inspection'}>
        <span className="step-badge"><ClipboardCheck size={17}/></span><span className="step-name">{complete?'Report':'Review inspection'}</span>
        <ChevronRight size={16}/>
      </button>
    </nav>
  </aside>
}

function InspectionItem({item,record,update}){
  const choice=record.answers[item.id]
  const note=record.notes[item.id]||''
  const [showNote,setShowNote]=useState(!!note)
  const visible=showNote||choice==='issue'
  const field=useRef(null)
  const toggleNote=()=>{
    if(choice==='issue'&&visible)field.current?.focus()
    else {
      if(!visible)requestAnimationFrame(()=>field.current?.focus())
      setShowNote(!visible)
    }
  }
  return <div className={'inspection-item'+(choice==='issue'?' needs-attention':'')}>
    <div className="check-row">
      <div className="check-description">
        <h3 id={'check-'+item.id}>{item.title}</h3>
        <p>{item.hint}</p>
      </div>
      <div className="check-actions" role="group" aria-labelledby={'check-'+item.id}>
        <button className="choose-pass" aria-pressed={choice==='pass'} onClick={()=>update(answer(record,item,'pass'))}><Check size={16}/>Pass</button>
        <button className="choose-issue" aria-pressed={choice==='issue'} onClick={()=>update(answer(record,item,'issue'))}><TriangleAlert size={15}/>Issue</button>
        {item.optional&&<button className="choose-na" aria-pressed={choice==='na'} onClick={()=>update(answer(record,item,'na'))} title="Not fitted to this motorcycle">N/A</button>}
        <button className={'note-toggle'+(note?' has-note':'')} aria-label={'Note for '+item.title} title="Add or edit note" aria-expanded={visible}
          onClick={toggleNote}><MessageSquarePlus size={17}/></button>
      </div>
    </div>
    {visible&&<textarea ref={field} className="inspection-note" aria-label={item.title+' notes'} value={note}
      onChange={e=>update(amended(record,{notes:{...record.notes,[item.id]:e.target.value}}))}
      maxLength={1200} rows={2} placeholder={choice==='issue'?'Describe the issue and what needs attention…':'Record a reading or add a note…'}/>}
  </div>
}

function Checks({record,update,jump}){
  const {step,answers}=record
  const section=checklist[step]
  const stats=counts(answers,section.items)
  return <section className="panel checks-panel">
    <div className="checks-heading">
      <div><div className="kicker">Section {step+1} of {endStep}</div><h2 tabIndex={-1}>{section.title}</h2></div>
      <span className={'section-count'+(!stats.remaining&&!stats.issue?' section-done':'')}>{stats.done} / {section.items.length}</span>
    </div>
    {section.items.some(i=>i.optional)&&<p className="na-info">Choose N/A only if the part is not fitted to your motorcycle.</p>}
    {section.items.map(item=><InspectionItem key={item.id} {...{item,record,update}}/>)}
    <div className="check-footer">
      {step>0?<button className="prev-step" onClick={()=>jump(step-1)}><ArrowLeft size={16}/>Back</button>:<span/>}
      <button className="primary next-step" onClick={()=>jump(step+1)}>{step===endStep-1?'Review inspection':'Next section'}<ArrowRight size={17}/></button>
    </div>
  </section>
}

function Issues({progress,record,jump}){
  return <div className="issues-notice" role="status">
    <TriangleAlert size={19}/>
    <div><strong>{issueText(progress.issue)} flagged</strong>
      <p>Do not ride until {progress.issue===1?'the issue is':'all issues are'} resolved and the motorcycle has been rechecked.</p>
      {record.step===endStep&&checklist.map((s,i)=>s.items.filter(item=>record.answers[item.id]==='issue').map(item=>
        <button key={item.id} onClick={()=>jump(i)}>{item.title}{record.notes[item.id]?' · '+record.notes[item.id]:''}<ChevronRight size={14}/></button>
      ))}
    </div>
  </div>
}

function Report({record,progress,patch,jump,complete,openNew}){
  const done=!!record.completed
  const next=checklist.findIndex(section=>counts(record.answers,section.items).remaining>0)
  return <section className="panel checks-panel report">
    <div className="checks-heading">
      <div><div className="kicker">{done?'Inspection complete':'T-CLOCS'}</div>
        <h2 tabIndex={-1}>{done?'Inspection report':'Review inspection'}</h2></div>
      <button className="outline" onClick={()=>exportInspection(record)}><Download size={16}/>Export CSV</button>
    </div>
    <div className="review-stats">
      <strong className="passed">{progress.pass} passed</strong><strong className="flagged">{issueText(progress.issue)}</strong>
      <span>{progress.na} N/A</span><span>{progress.remaining} unchecked</span>
    </div>
    {!done&&progress.remaining>0&&<div className="incomplete">
      <p>Record a result for every check to finish this inspection.</p>
      <button className="link" onClick={()=>jump(next)}>Continue checks<ArrowRight size={15}/></button>
    </div>}
    {checklist.map((section,i)=>{
      const stats=counts(record.answers,section.items)
      return <details key={i} id={'review-'+i} className="review-group">
        <summary><span className="step-badge">{section.letter}</span><strong>{section.title}</strong>
          <small>{stats.issue?<TriangleAlert size={15}/>:null} {stats.done}/{section.items.length}</small>
          <ChevronDown size={16}/>
        </summary>
        {section.items.map(item=><div key={item.id} className="result-line">
          <span>{item.title}</span><b className={'result-'+record.answers[item.id]}>{resultLabel[record.answers[item.id]]||'Unchecked'}</b>
          {record.notes[item.id]&&<p>{record.notes[item.id]}</p>}</div>)}
        {!done&&<button className="link" onClick={()=>jump(i)}>Edit section<ArrowRight size={14}/></button>}
      </details>
    })}
    {(!done||record.summary)&&<div className="overall-notes">
      <label htmlFor="inspection-notes">Inspection notes</label>
      {done?<p>{record.summary}</p>:<textarea id="inspection-notes" className="inspection-note" rows={3} maxLength={2000}
        value={record.summary} onChange={e=>patch({summary:e.target.value})} placeholder="Add any follow-up work or reminders…"/>}
    </div>}
    {!progress.issue&&!progress.remaining&&<p className="report-guidance">No issues recorded. If you’re unsure about any check, have a qualified mechanic inspect the bike before riding.</p>}
    <div className="check-footer">
      {done?<span className="report-time">Completed at {time.format(record.completed)}</span>:<button className="prev-step" onClick={()=>jump(endStep-1)}><ArrowLeft size={16}/>Back</button>}
      {!done&&<button className="primary" disabled={!!progress.remaining} onClick={complete}><ClipboardCheck size={17}/>Finish inspection</button>}
      {done&&<button className="primary" onClick={openNew}><Plus size={17}/>New inspection</button>}
    </div>
  </section>
}

export function Inspections({log,saved}){
  const [modal,setModal]=useState('')
  const {record,records,update,start,select,stored,storageError}=log
  const progress=counts(record.answers)
  const close=()=>setModal('')
  const patch=changes=>update(amended(record,changes))
  const area=useRef(null)
  const top=()=>window.scrollTo(0,0)
  function jump(step){
    if(record.completed){
      if(step===endStep){top();return}
      const group=document.getElementById('review-'+step)
      group.open=true
      group.scrollIntoView({block:'start'})
      return
    }
    patch({step})
    requestAnimationFrame(()=>{
      if(!area.current)return
      if(area.current.getBoundingClientRect().top<0)area.current.scrollIntoView({block:'start'})
      area.current.querySelector('.checks-heading h2')?.focus({preventScroll:true})
    })
  }
  function choose(bikeId,label){
    const changed=record.bikeId!==bikeId || record.label!==label
    if(modal==='new')start(bikeId,label)
    else if(changed){
      if((record.bikeId||record.label)&&(progress.done||Object.keys(record.notes).length||record.mileage||record.summary)) start(bikeId,label,true)
      else patch({bikeId,label})
    }
    close()
    top()
  }
  const complete=()=>{if(!progress.remaining){update(finish(record));top()}}
  const openHistory=()=>setModal('history')
  const openNew=()=>setModal('new')
  const done=!!record.completed
  const olderDraft=stored&&!done&&date.format(record.started)!==date.format(Date.now())
  return <div className="inspections">
    <div className="page-intro inspection-intro">
      <div><h1>Pre-ride inspection</h1>
        <p><Clock3 size={15}/>{date.format(record.completed||record.started)}<span>·</span>
          {storageError?'Session only':done?'Saved in this browser':stored?'Draft saved in this browser':'Progress saves in this browser'}</p>
      </div>
      <div className="inspection-tools">
        <button className="outline" onClick={openHistory} aria-label="Inspection history" title="Inspection history"><History size={17}/>History{records.length>0&&<span>{records.length}</span>}</button>
        <button className="primary" onClick={openNew} aria-label="New inspection" title="New inspection"><Plus size={18}/><span>New<span> inspection</span></span></button>
      </div>
    </div>
    {storageError&&<p className="storage-warning" role="alert">Browser storage is unavailable. Export your results before closing or reloading the app.</p>}
    {olderDraft&&<div className="earlier-draft panel">
      <p>This draft is from {date.format(record.started)}. Check the bike again before your next ride.</p>
      <button className="link" onClick={()=>{start(recordBike(record)?.id||null,record.label);top()}}>Start fresh<ArrowRight size={16}/></button>
    </div>}
    <div className="inspection-grid" ref={area}>
      <Steps {...{record,progress,jump}}/>
      <div className="inspection-work">
        <BikeBar record={record} patch={patch} choose={()=>setModal('choose')} scan={()=>setModal('vin')}/>
        {progress.issue>0&&<Issues {...{progress,record,jump}}/>}
        {record.step===0&&<TyrePanel bike={recordBike(record)} inspection/>}
        {checklist[record.step]?.letter==='O'&&<OilPanel bike={recordBike(record)} inspection/>}
        {record.step===endStep?<Report {...{record,progress,patch,jump,complete,openNew}}/>:
          <Checks key={record.id+'-'+record.step} {...{record,update,jump}}/>}
        <p className="inspection-footnote">Based on the Motorcycle Safety Foundation’s <a href={checklistSource} {...ext}>T-CLOCS checklist (PDF) <ArrowUpRight size={13}/></a>. Use your motorcycle’s manual for specifications and procedures.</p>
      </div>
    </div>
    {modal==='vin'&&<VinScanner context="inspection" choose={b=>choose(b.id,'')} close={close}/>}
    {modal==='history'&&<InspectionHistory records={records} remove={log.remove} close={close} onSelect={id=>{select(id);close();top()}}/>}
    {(modal==='choose'||modal==='new')&&<BikePicker {...{saved,record,records,choose,close}} creating={modal==='new'}/>}
  </div>
}
