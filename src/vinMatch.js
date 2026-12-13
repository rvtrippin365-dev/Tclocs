// vPIC names can differ from UK catalogue names. Each alias is scoped to a
// stable motorcycle ID and checked only within its make. Compare whole names:
// e.g. BMW's R 1200 R, RT and RS cannot be distinguished by prefix matching.
const compact=value=>String(value??'').toUpperCase().normalize('NFKD').replace(/[^A-Z0-9]/g,'')
const makeAliases=new Map([
  ['BMWMOTORRAD','BMW'],['BENELLIQJSRL','Benelli'],['HARLEYDAVIDSONMOTORCOMPANY','Harley-Davidson'],
  ['INDIANMOTORCYCLE','Indian'],['INDIANMOTORCYCLES','Indian'],['TRIUMPHMOTORCYCLES','Triumph']
])
const aliases={
  // Aprilia and Benelli
  202:'RSV Mille|RSV 1000',214:'Tuono V4 1100',176:'Tornado Tre 900|Tornado Tre 1130',
  // Harley-Davidson designations and common vPIC model names
  19:'XL 883|XLH 883|Sportster XL 883',27:'XL 1200|Sportster XL 1200',
  59:'FLFBS|Fat Boy 114',110:'FLHCS|Heritage Classic 114|Heritage Classic',
  115:'FLHR|FLHRI|FLHRC|FLHRCI|Road King Classic|Touring Road King',
  117:'V-Rod|VRSC',124:'FXDB|FXDBI|Dyna Street Bob',129:'FXDF|Dyna Fat Bob',
  177:'FXBR',191:'FLHX|Touring Street Glide',222:'FXST',237:'FXDL|FXDLI|Dyna Low Rider',
  256:'FLHT|FLHTC|FLHTCI|FLHTCUI|Touring Electra Glide',300:'FXD|Dyna Super Glide',339:'FLSB',
  // Honda model codes, regional names and common ABS designations
  21:'CBR1000RA',28:'VFR800A|Interceptor 800',30:'CBR600RA',36:'NC750XA|NC750XD',
  41:'CB600F|599|CB599',93:'CRF1000L|CRF1000A|CRF1000D|Africa Twin 1000',
  94:'CBR929RR',103:'CBR1000SP',109:'CBF600N',113:'CBF1000A',
  161:'CRF1100L|CRF1100AL|CRF1100DL|Africa Twin 1100',174:'GL1800|GL1800 Gold Wing',
  181:'CBR1100X|CBR1100XX|Super Blackbird',203:'NT650V',204:'NT700V',226:'VT750C',
  254:'CBR600R3',275:'CB750A|Hornet 750',307:'XL650V|Transalp 650',324:'CMX1100A|Rebel 1100',
  331:'XL750|Transalp 750',344:'VFR1200X|Crosstourer',345:'CB900F|919|CB900 Hornet',
  352:'FJS600|FSC600',359:'X-ADV',361:'VFR800X|Crossrunner',
  // KTM and Kawasaki
  142:'1290 Super Duke R',378:'790 Adv',386:'890 Adv',
  32:'ZX-6R|ZX636|ZX636KRFAL',53:'ZX-6R|ZX600J3',46:'ZX-10R|ZX1000E8F',
  56:'Ninja 1000|ZX1000WJF',61:'Ninja 650R|EX650A6F',63:'Z750|ZR750J1H',74:'Ninja ZX-14R|ZX-14R',
  77:'KLE650|LE650',126:'ZX1002KRFAL',159:'EX650PRFAL',160:'KLZ1000',166:'EN650',
  199:'ZX-12R',242:'ZX-9R',259:'VN900',342:'Concours 14|ZG1400',383:'ZRX1200R',
  // Royal Enfield and Suzuki
  87:'INT 650',48:'DL650|DL650A',52:'GSF600|GSF600S|Bandit 600S',57:'Hayabusa|GSX1300R',
  58:'GSF650|GSF650S|Bandit 650S',85:'GSF1200|GSF1200S|Bandit 1200S',
  122:'GSF1250|GSF1250S|Bandit 1250S',195:'SV1000S',287:'Boulevard C50',290:'GSX1250FA',320:'AN650',
  // Triumph and Yamaha
  114:'Explorer',127:'Bonneville Speedmaster',136:'Street Twin|Street Twin 900|Speed Twin 900',
  193:'Trident 660',225:'Street Scrambler|Scrambler 900',276:'Thruxton RS|Thruxton 1200R',360:'Sprint GT',
  8:'R1',15:'R6',25:'FZ-07',34:'FZ-09',81:'FJ-09',92:'FZ-10',106:'XTZ690',
  143:'Tracer 7|Tracer 700|MTT690',175:'Tracer 9 GT+',238:'MTM890',312:'V Star 650|XVS650A',
  367:'V Star 950|XVS950A',370:'V Star 1100|XVS1100A'
}

// A family name, variant or broader code is useful for a shortlist, never
// sufficient to assert a matching edition. Some names span different engines.
const families={
  2:'R1200GS Adventure',14:'R1250GS Adventure',66:'R1300GS Adventure',350:'F850GS Adventure',
  19:'Sportster|Iron 883|XL883L|XL883R|Sportster 883 Custom|Sportster 883 Low',
  27:'Sportster|Iron 1200|XL1200C|XL1200S|XL1200X|Sportster 1200 Custom|1200 Custom',
  59:'FLSTF|FLSTFI|Fat Boy 103',110:'FLHC|FLSTC|FLSTCI|Heritage Softail Classic',
  115:'FLHRXS|Road King Special',117:'Night Rod|V-Rod Muscle',124:'FXBB|FXBBS|Street Bob 114',
  129:'FXFB|FXFBS|Fat Bob 114',177:'FXBRS|Breakout 114',
  191:'FLHXS|FLHXST|Street Glide Special|Street Glide ST',237:'FXLR|FXLRS|FXLRST|Low Rider S|Low Rider ST',
  256:'Electra Glide Classic|Electra Glide Standard|Electra Glide Ultra Classic|Ultra Classic Electra Glide',
  41:'Hornet',93:'Africa Twin|Africa Twin Adventure Sports',161:'Africa Twin|Africa Twin Adventure Sports',
  174:'Gold Wing|Gold Wing Tour',226:'Shadow 750',275:'Hornet|CB750 Hornet E-Clutch',
  307:'Transalp',331:'Transalp',345:'Hornet',352:'Silver Wing',
  4:'Street Triple R|Street Triple RS|Street Triple S',98:'Speed Triple 1050R',107:'Sprint ST',
  141:'Super Adventure|Super Adventure S|Super Adventure T',142:'Super Duke R',351:'Super Duke GT',
  378:'790/890 Adv|790/890 Adv R|790 Adventure R',386:'790/890 Adv|790/890 Adv R|890 Adventure R',
  32:'ZX600',53:'ZX600',61:'EX650',159:'EX650',120:'Z900RS Cafe',170:'ER650',116:'ER650',
  364:'Continental GT',48:'V-Strom 650XT|DL650XT',11:'SV650S',8:'YZF-R1M',34:'MT-09 SP',
  175:'Tracer 9 GT',214:'Tuono V4 1100 Factory|Tuono V4 1100 RR',341:'RSV4 R|RSV4 Factory',
  379:'848 EVO',249:'Panigale V4 S',401:'MT-03'
}

// Only use capacity to rule out conflicting evidence, never as the sole match.
const capacities={
  8:998,15:599,25:689,34:[847,890],92:998,93:998,161:1084,174:1833,141:1301,142:1301,
  351:1301,352:582,364:648,140:[652,798],94:[893,918,929],32:636,53:599,401:660
}
function compatible(bike,cc){
  if(!cc)return true
  // Accept common rounding of advertised displacement (e.g. 650 vs 649 cc).
  const sizes=capacities[bike.id]??bike.model.match(/(?:[4-9]\d{2}|1\d{3})(?!\d)/g)
  return !sizes||[].concat(sizes).some(size=>Math.abs(Number(size)-cc)<=Number(size)*0.06)
}
function modelTerms(value,make){
  const name=compact(make)
  return [value,...String(value??'').split(/[(),/;|]/)].map(part=>{
    const key=compact(part).replace(/ABS$/,'')
    return key.startsWith(name)?key.slice(name.length):key
  }).filter(Boolean)
}
const names=list=>(list||'').split('|').filter(Boolean).map(compact)

export function matchBikes(decoded,bikes){
  const d=decoded||{}
  const year=/^(19|20)\d{2}$/.test(String(d.ModelYear))?Number(d.ModelYear):null
  const type=compact(d.VehicleType)
  const brand=compact(d.Make)
  const make=type&&type!=='MOTORCYCLE'?'':makeAliases.get(brand)||bikes.find(b=>compact(b.make)===brand)?.make||''
  const none={make,year,candidates:[],exact:false}
  if(!make)return none

  const label=String(d.Model??'')
  const suffix=label.match(/ · ((?:19|20)\d{2})$/)
  if(suffix&&year&&Number(suffix[1])!==year)return none
  const model=modelTerms(suffix?label.slice(0,suffix.index):label,make)
  const extra=[d.Series,d.Series2,d.Trim,d.Trim2].flatMap(v=>modelTerms(v,make))
  const cc=Number(d.DisplacementCC)||Number(d.DisplacementL)*1000
  const found=[]
  for(const bike of bikes){
    if(bike.make!==make||!compatible(bike,cc))continue
    // The two ZX-6R records have a year suffix in the catalogue.
    const base=compact(bike.model.replace(/ · \d{4}$/,''))
    const primary=[base,...names(aliases[bike.id])]
    const all=[...primary,...names(families[bike.id])]
    const direct=model.some(term=>all.includes(term))
    const corroborated=extra.some(term=>primary.includes(term))
    if(!direct&&!corroborated&&!extra.some(term=>all.includes(term)))continue
    // The smaller MT-03 sold from 2016 is not the directory's XT660-based bike.
    if(bike.id===401&&!cc&&(!year||year>=2016)&&!primary.includes(model[0]))continue
    const listed=bike.yearBasis==='listed'&&bike.referenceYears.includes(year)
    const gap=year?Math.min(...bike.referenceYears.map(y=>Math.abs(y-year))):0
    found.push({bike,base,listed,direct,corroborated,gap,strong:primary.includes(model[0])})
  }
  if(!found.length)return none
  // Extra fields on their own may contain generic trim names. Never use one
  // to override a different, unrecognised model.
  if(model.length&&!found.some(x=>x.direct))return none
  const conflicts=new Set(found.map(x=>x.base)).size>1
  const listed=found.filter(x=>x.listed)
  const results=!conflicts&&listed.length?listed:found
  const validCodes=String(d.ErrorCode??'').split(',').every(c=>['','0','6'].includes(c.trim()))
  const verifyTrim=[d.Trim,d.Trim2].some(v=>v&&!['ABS','STANDARD','BASE'].includes(compact(v)))
  const exact=validCodes&&!verifyTrim&&!conflicts&&results.length===1&&results[0].listed&&results[0].strong
  const ordered=results.sort((a,b)=>b.direct-a.direct||b.corroborated-a.corroborated||
    b.listed-a.listed||b.strong-a.strong||a.gap-b.gap)
  return {make,year,candidates:ordered.map(x=>x.bike),exact}
}
