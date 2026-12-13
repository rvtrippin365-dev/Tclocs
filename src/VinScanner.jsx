import {useEffect,useRef,useState} from 'react'
import {AlertCircle,ArrowRight,Camera,Check,ChevronRight,ImagePlus,LoaderCircle,LockKeyhole,ScanLine,Search,X} from 'lucide-react'
import {Logo,Modal} from './ui'
import {bikes,bikesById,baseFilter,getResults,modelFor,yearLabel} from './data'
import {normaliseVIN,validVIN,checksumMatches,decodeVIN,pairingKey} from './vin'
import {matchBikes} from './vinMatch'
import {capture,photoCanvas,readBarcode,readText} from './vinReader'

export function ScanButton({onClick}){
  return <button type="button" className="scan-vin" aria-label="Scan VIN" onClick={onClick}><ScanLine size={18}/>Scan VIN</button>
}

function CameraView({onRead,onCapture,onStop}){
  const video=useRef(null)
  const [ready,setReady]=useState(false)
  useEffect(()=>{
    let stream,timer,closed=false
    const el=video.current
    function stop(){
      closed=true
      clearTimeout(timer)
      stream?.getTracks().forEach(track=>track.stop())
      el.srcObject=null
    }
    const leave=()=>{if(!closed){stop();onStop()}}
    const hide=()=>{if(document.hidden)leave()}
    const check=async()=>{
      if(closed)return
      try{
        const vin=await readBarcode(capture(el,true),true)
        if(closed)return
        if(vin){stop();onRead(vin);return}
      }catch{/* Wait for the next frame. */}
      if(!closed)timer=setTimeout(check,340)
    }
    async function start(){
      try{
        stream=await navigator.mediaDevices.getUserMedia({
          video:{facingMode:{ideal:'environment'},width:{ideal:1920},height:{ideal:1080}},audio:false
        })
        if(closed){stop();return}
        stream.getVideoTracks()[0].addEventListener('ended',leave)
        el.srcObject=stream
        await el.play()
        if(!closed){setReady(true);check()}
      }catch(error){
        if(closed)return
        stop()
        onStop(error.name==='NotAllowedError'?'Camera access was denied. Allow camera access in your browser, choose a photo or type the VIN.':'Camera unavailable. Choose a photo or type the VIN instead.')
      }
    }
    document.addEventListener('visibilitychange',hide)
    window.addEventListener('pagehide',leave)
    start()
    return ()=>{
      stop()
      document.removeEventListener('visibilitychange',hide)
      window.removeEventListener('pagehide',leave)
    }
  },[])
  function take(){
    try{onCapture(capture(video.current,true))}
    catch{onStop('No camera image available. Try again or choose a photo.')}
  }
  return <div className="vin-camera">
    <div className="vin-preview"><video ref={video} muted autoPlay playsInline/>
      {ready?<div className="vin-target"/>:<span>Opening camera…</span>}
    </div>
    <p>Centre the barcode for an automatic scan. For a printed VIN, fit all 17 characters in the frame and tap Read text.</p>
    <div className="vin-buttons">
      <button className="primary" disabled={!ready} onClick={take}><Camera size={17}/>Read text</button>
      <button className="outline" onClick={()=>onStop()}><X size={17}/>Stop camera</button>
    </div>
  </div>
}

function PairingResults({result,choose,reset,context}){
  const {decoded,match,key,known,offline}=result
  const [browse,setBrowse]=useState(false)
  const [query,setQuery]=useState(!match.candidates.length?match.make||'':'')
  const [remember,setRemember]=useState(false)
  const [warning,setWarning]=useState('')
  const lookup=decoded&&[decoded.ModelYear,decoded.Make,decoded.Model,decoded.Trim].filter(Boolean).join(' · ')
  const unsupported=decoded?.VehicleType&&decoded.VehicleType.toUpperCase()!=='MOTORCYCLE'
  const manual=browse||!match.candidates.length
  const options=manual?getResults({...baseFilter,query},null):match.candidates
  function select(bike){
    if(remember&&key){
      try{localStorage.setItem(key,String(bike.id))}
      catch{
        setRemember(false)
        setWarning('This browser cannot save the link. Choose the bike again to continue without saving.')
        return
      }
    }
    choose(bike)
  }
  function forget(){
    try{localStorage.removeItem(key);reset()}
    catch{setWarning('Could not remove this link. Check browser storage permissions.')}
  }
  const title=known?'Linked on this device':offline?'VIN lookup unavailable':unsupported?'Not identified as a motorcycle':
    !match.candidates.length?'No matching bike found':match.exact?'Model and year match':'Possible match'
  const detail=known?'Check the bike before continuing.':offline?'Check your connection and try again, or select a bike below.':
    unsupported?'Check the VIN before selecting a bike.':!match.candidates.length?'Check the VIN or choose your bike from the directory.':
    match.exact?'Confirm the model year, trim and market before using the specifications.':
    'The edition, year or variant may differ. Only choose a bike if the listed reference applies to it.'
  return <div className="vin-result">
    <div className="vin-summary" role="status">
      <h3>{title}</h3>
      {lookup&&<strong>{lookup}</strong>}
      <p>{detail}</p>
      {known&&<button type="button" className="link" onClick={forget}>Forget this VIN link</button>}
    </div>
    {!known&&key&&<label className="vin-remember">
      <input type="checkbox" checked={remember} onChange={e=>setRemember(e.target.checked)}/>
      <span>Remember this VIN on this device<small>Stores a fingerprint and the selected bike locally.</small></span>
    </label>}
    {warning&&<p className="vin-warning" role="alert">{warning}</p>}
    {manual&&<div className="picker-search">
      <Search size={18}/><input placeholder="Search all bikes by make or model" aria-label="Search all bikes" value={query} onChange={e=>setQuery(e.target.value)}/>
      {query&&<button type="button" className="icon-button" aria-label="Clear bike search" onClick={()=>setQuery('')}><X size={16}/></button>}
    </div>}
    <div className="vin-options">
      {options.map(b=><button type="button" className="vin-option" key={b.id} onClick={()=>select(b)}>
        <Logo make={b.make}/><span><strong>{b.make} {modelFor(b)}</strong><small>{yearLabel(b)} · {context==='inspection'?'Use in checklist':'View bike'}</small></span><ChevronRight size={18}/>
      </button>)}
      {!options.length&&<p>No bikes match this search.</p>}
    </div>
    {!manual&&!known&&<button type="button" className="link" onClick={()=>setBrowse(true)}>Choose a different bike</button>}
  </div>
}

export function VinScanner({close,choose,context='directory'}){
  const [vin,setVin]=useState('')
  const [camera,setCamera]=useState(false)
  const [result,setResult]=useState(null)
  const [status,setStatus]=useState('')
  const [busy,setBusy]=useState('')
  const [error,setError]=useState('')
  const input=useRef(null)
  const file=useRef(null)
  const active=useRef(null)
  const valid=validVIN(vin)
  function cancel(){
    active.current?.abort()
    active.current=null
    setBusy('')
  }
  useEffect(()=>()=>active.current?.abort(),[])
  function edit(value){
    cancel()
    setVin(normaliseVIN(value))
    setResult(null)
    setError('')
    setStatus('')
  }
  function scanned(code){
    setCamera(false)
    edit(code)
    setStatus('VIN read. Check all 17 characters before looking it up.')
  }
  async function readPhoto(source){
    setCamera(false)
    edit('')
    const job=new AbortController()
    active.current=job
    setBusy('Reading barcode…')
    let timer
    try{
      const canvas=source instanceof File?await photoCanvas(source):source
      if(job.signal.aborted)return
      let value=await readBarcode(canvas)
      if(job.signal.aborted)return
      if(!value){
        setBusy('Loading text reader…')
        timer=setTimeout(()=>job.abort(),45000)
        value=await readText(canvas,job.signal,()=>setBusy('Reading printed VIN…'))
      }
      if(active.current!==job)return
      if(value)scanned(value)
      else setError('Couldn’t read a complete VIN. Try a closer, well-lit photo with one VIN, or type it below.')
    }catch(e){
      if(active.current===job)setError(e.message==='Photo too large'?'Use a photo under 25 MB.':'Couldn’t read the image. Check your connection, try another photo or type the VIN below.')
    }finally{
      clearTimeout(timer)
      if(active.current===job){active.current=null;setBusy('')}
    }
  }
  async function find(e){
    e.preventDefault()
    if(!valid||busy)return
    setResult(null)
    setStatus('')
    setError('')
    const job=new AbortController()
    active.current=job
    setBusy('Finding your bike…')
    const timer=setTimeout(()=>job.abort(),12000)
    let key=null
    try{
      let known
      try{
        key=await pairingKey(vin)
        known=key&&bikesById.get(Number(localStorage.getItem(key)))
      }catch{key=null}
      if(active.current!==job)return
      if(known){
        setResult({key,known,match:{candidates:[known]}})
      }else{
        const decoded=await decodeVIN(vin,job.signal)
        if(active.current===job){
          const match=matchBikes(decoded,bikes)
          if(!checksumMatches(vin))match.exact=false
          setResult({key,decoded,match})
        }
      }
    }catch{
      if(active.current===job)setResult({key,offline:true,match:{candidates:[]}})
    }finally{
      clearTimeout(timer)
      if(active.current===job){active.current=null;setBusy('')}
    }
  }
  const hint=vin&&!valid?(vin.length>17?'The VIN is too long.':/[^A-HJ-NPR-Z0-9]/.test(vin)?'VINs use letters and numbers except I, O and Q.':
    vin.length===17?'Check the VIN. It must start with a letter or 1–9 and end in four digits.':'Enter all 17 characters.'):
    valid&&!checksumMatches(vin)?'Double-check the VIN. Its check digit differs from the North American standard, which some markets do not use.':''
  return <Modal title="Scan VIN" close={close}>
    <div className="drawer-body vin-scanner">
      {camera?<CameraView onRead={scanned} onCapture={readPhoto} onStop={message=>{setCamera(false);setError(message||'')}}/>:<>
        {!result&&<div className="vin-start">
          <div className="vin-icon"><ScanLine size={28}/></div>
          <h2>Find your motorcycle</h2>
          <p>Scan the barcode or printed VIN on the frame or manufacturer’s label. You can also enter it below.</p>
          <div className="vin-buttons">
            <button className="primary vin-camera-start" disabled={!!busy} onClick={()=>{edit('');setCamera(true)}}><Camera size={18}/>Open camera</button>
            <button className="outline" disabled={!!busy} onClick={()=>file.current.click()}><ImagePlus size={18}/>Choose photo</button>
          </div>
          <input hidden type="file" ref={file} accept="image/*" aria-label="VIN photo" onChange={e=>{
            const f=e.target.files?.[0]
            e.target.value=''
            if(f)readPhoto(f)
          }}/>
        </div>}
        <form onSubmit={find} autoComplete="off">
          <div className="vin-label">
            <label htmlFor="vin-code">Vehicle identification number</label>
            <span>{vin.length}/17</span>
          </div>
          <div className="vin-field">
            <input id="vin-code" ref={input} spellCheck={false} autoCapitalize="characters" autoCorrect="off" autoComplete="off" value={vin}
              placeholder="17-character VIN" aria-describedby="vin-note" onChange={e=>edit(e.target.value)}/>
            {vin&&<button type="button" className="icon-button" aria-label="Clear VIN" onClick={()=>{edit('');input.current.focus()}}><X size={17}/></button>}
          </div>
          <div id="vin-note" aria-live="polite">
            {status&&<p className="vin-status"><Check size={16}/>{status}</p>}
            {(error||hint)&&<p className="vin-warning"><AlertCircle size={16}/>{error||hint}</p>}
          </div>
          {busy?<div className="vin-progress" role="status"><LoaderCircle size={17}/>{busy}<button type="button" onClick={cancel}>Cancel</button></div>:
            !result&&<button className="primary vin-find" type="submit" disabled={!valid}>Find bike<ArrowRight size={17}/></button>}
          {result&&<div className="vin-reset"><button type="button" className="link" onClick={()=>edit('')}>Scan another VIN</button>
            {result.offline&&<button className="link" type="submit">Retry lookup</button>}</div>}
        </form>
        {result?<PairingResults result={result} choose={choose} context={context} reset={()=>edit(vin)}/>:
          <div className="vin-privacy"><LockKeyhole size={16}/><p>Photos stay on your device. Find bike checks saved links first. For new VINs, it sends 10 characters to the US NHTSA decoder. The serial number stays private. Coverage varies by country.</p></div>}
      </>}
    </div>
  </Modal>
}
