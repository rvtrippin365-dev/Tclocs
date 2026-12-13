import {useEffect,useRef} from 'react'
import {Bookmark, ClipboardCheck, ChevronDown, Info, LayoutGrid, Moon, Search, Sun, X} from 'lucide-react'
import {logos} from 'app-assets'
import {nameFor} from './data'

export function Wordmark(){
  return <span className="wordmark" aria-label="TCLOCS">
    <svg viewBox="0 0 44 29" aria-hidden="true">
      <path d="M0 29 13 0h5L5 29H0Zm9 0L22 0h7L16 29H9Zm11 0L33 0h11L31 29H20Z" fill="currentColor"/>
    </svg><strong>TCLOCS</strong>
  </span>
}
export function Header({view,go,count,about,dark,setDark}){
  return <header className="header"><div className="wrap navbar">
    <button className="brand-button" aria-label="TCLOCS home" onClick={()=>go('directory',true)}><Wordmark/></button>
    <nav aria-label="Main navigation">
      {[[LayoutGrid,'directory','Directory'],[ClipboardCheck,'inspections','Inspections'],[Bookmark,'saved','Saved']].map(([Icon,key,label])=>
        <button key={key} aria-current={view===key?'page':undefined} onClick={()=>go(key)}>
          <Icon size={18}/>{label}{key==='saved' && count>0 && <span className="saved-count">{count}</span>}
        </button>)}
    </nav>
    <div className="utilities">
      <button className="about" aria-label="About TCLOCS" title="About TCLOCS" onClick={about}><Info size={18}/><span>About TCLOCS</span></button>
      <i/>
      <button className="icon-button theme" aria-label={dark?'Switch to light mode':'Switch to dark mode'} title={dark?'Light mode':'Dark mode'} onClick={()=>setDark(!dark)}>
        {dark?<Sun size={20}/>:<Moon size={20}/>}
      </button>
    </div>
  </div></header>
}

export function Logo({make}){
  const letters=make.split(/[ -]/).map(s=>s[0]).join('')
  return <span className={'logo '+(logos[make]?'':'initials')} aria-hidden="true">
    {logos[make]?<img src={logos[make]} alt=""/>:(letters.length>1?letters:make.slice(0,2)).toUpperCase()}
  </span>
}
export function Save({bike,saved,onSave,withText=false}){
  const active=saved.includes(bike.id)
  const label=active?'Remove '+nameFor(bike)+' from saved':'Save '+nameFor(bike)
  return <button className={(withText?'outline save-large':'icon-button')+' save'+(active?' marked':'')} aria-pressed={active}
      aria-label={label} title={label} onClick={e=>{e.stopPropagation();onSave(bike)}}>
    <Bookmark size={19} fill={active?'currentColor':'none'}/>{withText && (active?'Saved':'Save')}
  </button>
}
export function SearchBox({value,update,children}){
  const input=useRef(null)
  useEffect(()=>{
    const shortcut = e=>{
      if (e.key==='/' && !e.ctrlKey && !e.altKey && !e.metaKey && !['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName) && !document.querySelector('dialog[open]')){
        e.preventDefault()
        input.current.focus()
        input.current.select()
      }
    }
    document.addEventListener('keydown',shortcut)
    return ()=>document.removeEventListener('keydown',shortcut)
  },[])
  return <div className="search" role="search">
    <Search size={21}/>
    <input ref={input} type="search" value={value} onChange={e=>update(e.target.value)}
      aria-label="Search by make or model" placeholder={children?'Make or model…':'Search by make or model…'}
      spellCheck="false" autoComplete="off"
      onKeyDown={e=>{if(e.key==='Escape'){e.preventDefault();update('')} if(e.key==='Enter')e.target.blur()}}/>
    {value?<button className="icon-button" aria-label="Clear search" onClick={()=>{update('');input.current.focus()}}><X size={19}/></button>:!children&&<kbd>/</kbd>}
    {children}
  </div>
}
export function Select({label,value,onChange,icon:Icon,children,shown,className=''}){
  return <div className={'select '+className+(value?' selected':'')}>
    {Icon && <Icon size={16}/>}<span>{shown}</span><ChevronDown size={15}/>
    <select aria-label={label} value={value} onChange={e=>onChange(e.target.value)}>{children}</select>
  </div>
}
export function Modal({children,close,title,actions,wide=false}){
  const ref=useRef(null)
  useEffect(()=>{
    const node=ref.current
    const opener=document.activeElement
    node.showModal()
    node.querySelector('.close').focus({preventScroll:true})
    return ()=>{node.close();opener?.focus?.({preventScroll:true})}
  },[])
  return <dialog ref={ref} className={'drawer '+(wide?'wide':'')} aria-label={title} onCancel={e=>{e.preventDefault();close()}}
    onClick={e=>{if(e.target===ref.current && e.clientX<ref.current.getBoundingClientRect().left) close()}}>
    <div className="drawer-head">
      <strong>{title}</strong>
      <div className="drawer-actions">{actions}
        <button className="icon-button close" aria-label="Close" onClick={close}><X size={21}/></button>
      </div>
    </div>
    {children}
  </dialog>
}

