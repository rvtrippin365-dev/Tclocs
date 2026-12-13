import {useEffect,useMemo,useState} from 'react'
import {createRoot} from 'react-dom/client'
import './style.css'
import {Header} from './ui'
import {Directory} from './Directory'
import {Details} from './Details'
import {Inspections} from './Inspections'
import {useInspectionLog} from './useInspectionLog'
import './secondary.css'
import './responsive.css'
import './inspections.css'
import './tyres.css'
import './oil.css'
import './bikeFilters.css'
import './vin.css'
import {baseFilter,bikesById,getResults,nameFor,readLocal,storeLocal} from './data'

function routeInfo(){
  const [,view='directory',id]=location.hash.match(/^#(directory|tyres|oil|inspections)(?:\/model\/(\d+))?$/)||[]
  return {view,bike:id?bikesById.get(Number(id)):null}
}
function App() {
  const [route,setRoute]=useState(routeInfo)
  const {view,bike}=route
  const [dark,setDark]=useState(()=>readLocal('dark',false))
  const [filtersByView,setFilters]=useState({directory:baseFilter,tyres:{...baseFilter,mode:'tyres'},oil:{...baseFilter,mode:'oil'}})
  const inspections=useInspectionLog()
  const filters=filtersByView[view]||baseFilter
  const allRows=useMemo(()=>getResults(filters),[filters])
  const nearby=allRows
  const setForView=(view,filters)=>setFilters(old=>({...old,[view]:filters}))
  const patch=values=>{
    const target=values.mode||view
    setForView(target,{...filters,page:1,...values})
    if(target!==view)navigate(target)
  }
  const reset=()=>setForView(view,{...baseFilter,mode:filters.mode})
  const navigate=(view,sub='',replace=false)=>{
    const target='#'+view+sub
    if(location.hash!==target){
      history[replace?'replaceState':'pushState']({overlay:!!sub && (replace?history.state?.overlay:true)},'',target)
      setRoute(routeInfo())
    }
  }
  const go=(next,resetAll=false)=>{
    if(resetAll) setForView(next,baseFilter)
    navigate(next)
    window.scrollTo(0,0)
  }
  const close=()=>{
    if(history.state?.overlay)history.back()
    else navigate(view,'',true)
  }
  const open=(b)=>navigate(view,'/model/'+b.id)
  const inspect=(b)=>{
    inspections.start(b.id,'',true)
    navigate('inspections','',!!bike)
    window.scrollTo(0,0)
  }
  useEffect(()=>{
    const handle=()=>setRoute(routeInfo())
    window.addEventListener('popstate',handle)
    window.addEventListener('hashchange',handle)
    return ()=>{window.removeEventListener('popstate',handle);window.removeEventListener('hashchange',handle)}
  },[])
  useEffect(()=>{
    document.documentElement.dataset.theme=dark?'dark':'light'
    document.querySelector('meta[name=theme-color]').content=dark?'#1b1c20':'#ffffff'
    storeLocal('dark',dark)
  },[dark])
  useEffect(()=>{
    document.title='TCLOCS · '+(bike?nameFor(bike):view==='directory'?'Motorcycle Directory':view==='oil'?'Engine oil':view==='tyres'?'Tyre specifications':'Inspections')
  },[route])
  return <>
    <Header view={view==='tyres'||view==='oil'?'directory':view} {...{go,dark,setDark}}/>
    <main className="wrap">
      {view==='inspections'?<Inspections log={inspections}/>:<Directory {...{filters,patch,reset,allRows,open,inspect}}/>}
    </main>
    <footer className="wrap"><p>TCLOCS · Motorcycle directory and pre-ride inspections</p></footer>
    {bike && <Details mode={filters.mode} {...{bike,close,nearby,inspect}} browse={b=>navigate(view,'/model/'+b.id,true)}/>}
  </>
}
createRoot(document.getElementById('root')).render(<App/>)
