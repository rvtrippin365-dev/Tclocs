import {useEffect,useMemo,useState} from 'react'
import {createRoot} from 'react-dom/client'
import {BookmarkCheck,Info} from 'lucide-react'
import './style.css'
import {Header} from './ui'
import {Directory} from './Directory'
import {About,Details,OfflineLink} from './Details'
import {Inspections} from './Inspections'
import {useInspectionLog} from './useInspectionLog'
import './secondary.css'
import './responsive.css'
import './inspections.css'
import './tyres.css'
import './oil.css'
import './bikeFilters.css'
import './vin.css'
import {baseFilter,bikesById,getResults,nameFor,readLocal,readSaved,storeLocal} from './data'

function routeInfo(){
  const [,view='directory',sub='',id='']=location.hash.match(/^#(directory|tyres|oil|saved|inspections)(?:\/(about|model)(?:\/(\d+))?)?$/)||[]
  return {view,about:sub==='about',bike:sub==='model'?bikesById.get(Number(id)):null}
}
function App() {
  const [route,setRoute]=useState(routeInfo)
  const {view,about,bike}=route
  const [dark,setDark]=useState(()=>readLocal('dark',false))
  const [filtersByView,setFilters]=useState({directory:baseFilter,tyres:{...baseFilter,mode:'tyres'},oil:{...baseFilter,mode:'oil'},saved:baseFilter})
  const [saved,setSaved]=useState(readSaved)
  const [message,setMessage]=useState(null)
  const inspections=useInspectionLog()
  const savedView=view==='saved'
  const filters=filtersByView[view]||baseFilter
  const allRows=useMemo(()=>getResults(filters,savedView?saved:null),[filters,savedView,saved])
  const nearby=allRows
  const setForView=(view,filters)=>setFilters(old=>({...old,[view]:filters}))
  const patch=values=>{
    const target=savedView?'saved':values.mode||view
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
  const showAbout=()=>navigate(view,'/about')
  const onSave=(b)=>{
    const active=saved.includes(b.id)
    const list=active?saved.filter(n=>n!==b.id):[...saved,b.id]
    setSaved(list)
    const stored=storeLocal('saved',list)
    const note=stored?(active?'Removed from saved':b.make+' '+b.model+' saved'):'Bookmarks are only available in this session.'
    setMessage({text:note})
  }
  useEffect(()=>{
    const handle=()=>setRoute(routeInfo())
    const sync=e=>{if(e.key==='tclocs.saved')setSaved(readSaved())}
    window.addEventListener('popstate',handle)
    window.addEventListener('hashchange',handle)
    window.addEventListener('storage',sync)
    return ()=>{window.removeEventListener('popstate',handle);window.removeEventListener('hashchange',handle);window.removeEventListener('storage',sync)}
  },[])
  useEffect(()=>{
    document.documentElement.dataset.theme=dark?'dark':'light'
    document.querySelector('meta[name=theme-color]').content=dark?'#1b1c20':'#ffffff'
    storeLocal('dark',dark)
  },[dark])
  useEffect(()=>{
    document.title='TCLOCS · '+(bike?nameFor(bike):about?'About TCLOCS':view==='directory'?'Motorcycle Directory':view==='oil'?'Engine oil':view==='tyres'?'Tyre specifications':view==='inspections'?'Inspections':'Saved motorcycles')
  },[route])
  useEffect(()=>{
    if(!message)return
    const timer=setTimeout(()=>setMessage(null),2100)
    return ()=>clearTimeout(timer)
  },[message])
  return <>
    <Header view={view==='tyres'||view==='oil'?'directory':view} {...{go,dark,setDark}} about={showAbout} count={saved.length}/>
    <main className="wrap">
      {view==='inspections'?<Inspections log={inspections} saved={saved}/>:<Directory key={savedView?'saved':'directory'} {...{savedView,saved,onSave,filters,patch,reset,allRows,open,go,inspect}}/>}
    </main>
    <footer className="wrap"><p>TCLOCS · Motorcycle directory and pre-ride inspections</p>
      <div><button onClick={showAbout}><Info size={15}/>About TCLOCS</button><OfflineLink/></div>
    </footer>
    {bike && <Details mode={filters.mode} {...{bike,close,saved,onSave,nearby,inspect}} browse={b=>navigate(view,'/model/'+b.id,true)}/>}
    {about && <About close={close}/>}
    {!bike && message && <div className="toast" role="status"><BookmarkCheck size={18}/>{message.text}</div>}
  </>
}
createRoot(document.getElementById('root')).render(<App/>)
