import {ChevronLeft, ChevronRight, ClipboardCheck} from 'lucide-react'
import {Logo,Modal,Save} from './ui'
import {TyrePanel} from './Tyres'
import {OilPanel} from './Oil'
import {modelFor,yearLabel} from './data'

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
