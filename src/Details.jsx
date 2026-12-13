import {useState} from 'react'
import {ChevronLeft, ChevronRight, ClipboardCheck} from 'lucide-react'
import {Logo,Modal} from './ui'
import {TyrePanel} from './Tyres'
import {OilPanel} from './Oil'
import {TorquePanel} from './Torques'
import {modelFor,yearLabel} from './data'

function ModelContent({bike,inspect,initialYear}){
  const [year,setYear]=useState(bike.referenceYears.includes(Number(initialYear))?initialYear:'')
  return <div className="drawer-body">
    <div className="identity">
      <Logo make={bike.make}/>
      <div><div className="make-label">{bike.make} · {yearLabel(bike)}</div><h2>{modelFor(bike)}</h2></div>
    </div>
    <button className="inspect-model" onClick={()=>inspect(bike,year)}>
      <ClipboardCheck size={19}/>Inspect this motorcycle<ChevronRight size={17}/>
    </button>
    <TorquePanel bike={bike} year={year} onYear={setYear}/>
    <TyrePanel bike={bike} year={year}/>
    <OilPanel bike={bike} year={year}/>
  </div>
}

export function Details({bike,year,close,nearby,browse,inspect}){
  const index=nearby.indexOf(bike)
  const controls=index===-1?null:<>
    <button className="icon-button" title="Previous model" aria-label="Previous model" disabled={index<=0} onClick={()=>browse(nearby[index-1])}><ChevronLeft size={20}/></button>
    <button className="icon-button" title="Next model" aria-label="Next model" disabled={index>=nearby.length-1} onClick={()=>browse(nearby[index+1])}><ChevronRight size={20}/></button>
    <i/>
  </>
  return <Modal title="Model details" close={close} actions={controls}>
    <ModelContent key={bike.id} initialYear={year} {...{bike,inspect}}/>
  </Modal>
}
