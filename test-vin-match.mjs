import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {build} from 'esbuild'

const code=await build({entryPoints:['src/vinMatch.js'],bundle:true,write:false,format:'esm',platform:'node'})
const {matchBikes}=await import('data:text/javascript;base64,'+Buffer.from(code.outputFiles[0].contents).toString('base64'))
const {bikes}=JSON.parse(readFileSync('assets/data.json','utf8'))
const check=(Make,Model,ModelYear,ids,exact=false,extra={})=>{
  const result=matchBikes({Make,Model,ModelYear,VehicleType:'MOTORCYCLE',...extra},bikes)
  const context=JSON.stringify({Make,Model,ModelYear,...extra})
  assert.deepEqual(result.candidates.map(b=>b.id),ids,context)
  assert.equal(result.exact,exact,context)
  assert.ok(result.candidates.every(b=>bikes.includes(b)&&b.make===result.make))
  return result
}

// Exercise each entry with its full model name, including all year ranges.
// Reference publication dates must never turn into confirmed model years.
for(const b of bikes){
  for(const year of b.referenceYears){
    const row=check(b.make,b.model.replace(/ · \d{4}$/,''),String(year),b.id===293?[293,107]:[b.id],b.yearBasis==='listed')
    assert.equal(row.year,year)
    assert.equal(row.make,b.make)
  }
}

// vPIC DecodeVinValues responses to partial motorcycle VIN patterns.
check('HONDA','CBR600RR','2024',[30],true,{DisplacementCC:'599',ErrorCode:'6'})
check('BMW','R 1250 GS','2020',[14],true,{Series:'K50',DisplacementCC:'1254',ErrorCode:'6'})
check('BMW','R 1200 GS','2016',[2],false,{Series:'K51',Trim:'Adventure',DisplacementCC:'1170',ErrorCode:'6'})
check('YAMAHA','YZF-R1','2024',[8],true,{Series:'YZF1000',DisplacementL:'0.998',ErrorCode:'6'})
check('YAMAHA','FZ-07',2017,[25])
check('YAMAHA','R7',2023,[],false,{DisplacementCC:689})
check('YAMAHA','',2023,[],false,{ErrorCode:'6,14'})

// Distinguish one-letter differences and do not confuse an engine size with a model.
check('BMW','R1200R',2015,[321],true)
check('BMW','R 1200 RT',2017,[42],true)
check('BMW','R 1200 RS',2016,[308],true)
check('BMW','R 1200',2015,[])
check('BMW','S1000R',2018,[95],true)
check('BMW','S1000RR',2021,[35],true)
check('Yamaha','MT-03',2022,[],false,{DisplacementCC:321})
check('Yamaha','MT-03',2022,[])
check('Yamaha','MT-03',2007,[401],false,{DisplacementCC:660})
check('Yamaha','MT-07',2023,[],false,{DisplacementCC:'890'})
check('Yamaha','mt 07 abs',2023,[25],true)
check('Yamaha','TÉNÉRÉ-700',2025,[106],true)
check('Yamaha','MT-07 / MT-09',2024,[34,25])
check('Yamaha','MT-07',2023,[25,34],false,{Series:'MT-09'})
check('Yamaha','MT-07',2023,[25],false,{ErrorCode:'6,14'})
check('Yamaha','MT-07',2023,[],false,{VehicleType:'PASSENGER CAR'})
check('Yamaha','unrelated',2023,[],false,{Series:'MT-07'})
check('Yamaha','',2023,[25],false,{Series:'MT07'})
check('Yamaha','MT07','',[25])
check('Yamaha','MT07','2024',[25])
check('Kawasaki','ZX-6R',2002,[53],true)
check('Kawasaki','Ninja ZX-6R',2024,[32],true)
check('Kawasaki','Ninja ZX-6R',null,[32,53])
check('Kawasaki','Ninja ZX-6R',2014,[32,53])
check('Kawasaki','Ninja ZX-6R',2004,[53,32])
check('Kawasaki','Ninja ZX-6R · 2002',2024,[])
check('Kawasaki','Ninja ZX-6RR',2024,[])
check('Kawasaki','Ninja 650R',2006,[61],true)
check('Kawasaki','Ninja 650',2024,[159],true)
check('Kawasaki','Ninja 400',2024,[])
check('Kawasaki','Kawasaki Z900RS',2025,[120],true)
check('Honda','CBR600',2024,[254],true)
check('Honda','CBR600F',2005,[31],true)
check('Honda','CBR600RR',2024,[30],true)
check('Honda','Africa Twin',2019,[161],false,{DisplacementCC:1084})
check('Honda','NT650V',2002,[203],true)
check('Honda','NT650V',2007,[203])
check('Honda','Civic',2024,[])
check('Suzuki','DL650',2004,[48],true)
check('Suzuki','DL1000',2004,[])
check('Suzuki','GSX-R1000R',2024,[])
check('Harley Davidson','FLHX',2023,[191],true)
check('Harley-Davidson','FLHX / Street Glide',2023,[191])
check('Harley-Davidson','Sportster',2006,[19],false,{DisplacementCC:'883'})
check('Harley-Davidson','Sportster',2006,[19,27])
check('Harley-Davidson','Sportster',2006,[27,19],false,{Series:'XL1200'})
check('Harley-Davidson','Road Glide',2023,[])
check('Indian Motorcycle','Scout',2025,[218],true)
check('Indian Motorcycle','Chief',2025,[])
check('Royal Enfield','INT 650',2024,[87])
check('Other','MT07',2023,[])
assert.deepEqual(matchBikes(null,bikes),{make:'',year:null,candidates:[],exact:false})
console.log('Verified VIN matching against all directory entries, aliases and ambiguous or unsupported models.')
