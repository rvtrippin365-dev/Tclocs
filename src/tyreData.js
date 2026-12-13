import specs from './tyres.json'

export const tyreOptions={
  pressure:'Pressure listed',
  depth:'Numeric depth',
  both:'Both wheels complete',
  wear:'Wear guidance only',
  missing:'Missing figures'
}
export function tyreData(bike){return specs[bike.id]}
export function matchTyres(bike,mode){
  const {p,t,wear}=tyreData(bike)
  switch(mode){
    case 'any':return !!(p||t||wear)
    case 'pressure':return !!p
    case 'depth':return !!t
    case 'both':return !!(p&&t)&&![...p,...t].some(r=>r.includes('—'))
    case 'wear':return !!(wear&&!t)
    case 'missing':return !matchTyres(bike,'both')
    case 'none':return !p&&!t
    default:return true
  }
}
export const tyreSource=b=>tyreData(b).url||b.url
export const tyreScope=b=>tyreData(b).scope||b.edition||b.model
export function tyreCSV(rows){
  return [
    ['Make','Model / family','Applies to','Specification','Condition or limit','Front','Rear','Wear guidance','Notes','Unverified information','Source pages','Source or lookup'],
    ...rows.flatMap(b=>{
      const {p,t,wear,note,reason,ref}=tyreData(b)
      const section=(kind,data)=> (data||[['','','']]).map(row=>[
        b.make,b.model,tyreScope(b),kind,...row,wear,note,reason,ref,tyreSource(b)
      ])
      return [...section('Tyre pressure',p),...section('Tread depth',t)]
    })
  ]
}

