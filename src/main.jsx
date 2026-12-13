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
import {baseFilter,bikesById,getResults,nameFor,readLocal,storeLocal} from './data'

function routeInfo(){
  // Older specification links still open the corresponding bike.
  const [,section,id]=location.hash.match(/^#(directory|tyres|oil|inspections)(?:\/model\/(\d+))?$/)||[]
  const view=section==='inspections'?'inspections':'directory'
  return {view,bike:id?bikesById.get(Number(id)):null}
}
function App() {
  const [route,setRoute]=useState(routeInfo)
  const {view,bike}=route
  const [dark,setDark]=useState(()=>readLocal('dark',false))
  const [filters,setFilters]=useState(baseFilter)
  const inspections=useInspectionLog()
  const allRows=useMemo(()=>getResults(filters),[filters])
  const patch=values=>setFilters(old=>({...old,page:1,...values}))
  const reset=()=>setFilters(baseFilter)
  const navigate=(view,sub='',replace=false)=>{
    const target='#'+view+sub
    if(location.hash!==target){
      history[replace?'replaceState':'pushState']({overlay:!!sub && (replace?history.state?.overlay:true)},'',target)
      setRoute(routeInfo())
    }
  }
  const go=(next,resetAll=false)=>{
    if(resetAll) reset()
    navigate(next)
    window.scrollTo(0,0)
  }
  const close=()=>{
    if(history.state?.overlay)history.back()
    else navigate(view,'',true)
  }
  const open=(b)=>navigate(view,'/model/'+b.id)
  const inspect=(b,year=filters.year)=>{
    inspections.start(b.id,'',true,year)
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
    document.title='TCLOCS · '+(bike?nameFor(bike):view==='directory'?'Motorcycle Directory':'Inspections')
  },[route])
  return <>
    <Header {...{view,go,dark,setDark}}/>
    <main className="wrap">
      {view==='inspections'?<Inspections log={inspections}/>:<Directory {...{filters,patch,reset,allRows,open,inspect}}/>}
    </main>
    <footer className="wrap"><p>TCLOCS · Motorcycle directory and pre-ride inspections</p></footer>
    {bike && <Details year={filters.year} nearby={allRows} {...{bike,close,inspect}} browse={b=>navigate(view,'/model/'+b.id,true)}/>}
  </>
}
createRoot(document.getElementById('root')).render(<App/>)
