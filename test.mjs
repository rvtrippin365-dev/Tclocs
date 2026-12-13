import assert from 'node:assert/strict'
import {build} from 'esbuild'

const code = await build({entryPoints:['src/data.js'], bundle:true, write:false, format:'esm',platform:'node'})
const {bikes,bikesById,readSaved,baseFilter,getResults,modelFor,yearOptions,yearLabel,makes,isDirect,normalise,linkAction,exportModels,readLocal,storeLocal}=await import('data:text/javascript;base64,'+Buffer.from(code.outputFiles[0].contents).toString('base64'))
const find = query=>getResults({...baseFilter,query},null)
assert.equal(bikes.length,200)
assert.equal(makes.length,13)
assert.equal(new Set(bikes.map(b=>b.type)).size,6)
assert.equal(bikes.filter(b=>b.library).length,175)
assert.equal(bikes.filter(isDirect).length,180)
assert.ok(!('type' in baseFilter))
assert.equal(getResults(baseFilter,null).length,bikes.length)
assert.equal(bikes.filter(b=>b.type==='Model search').length,0)
assert.equal(getResults({...baseFilter,make:'Honda'},null).length,37)
assert.deepEqual(getResults(baseFilter,[]),[])
assert.deepEqual(getResults({...baseFilter,make:'BMW'},[1,2,3]),[bikes[0]])
assert.equal(find('this-is-not-a-motorcycle').length,0)
for(const [q,id] of Object.entries({'R 1200 R':321,'Yamaha MT07':25,'CB750 Hornet':275,'MT-03':401,'TMAX 530':278})){
  assert.deepEqual(find(q).map(b=>b.id),[id],q)
}
assert.deepEqual(find('Ninja ZX-6R').map(b=>b.model),['Ninja ZX-6R · 2002','Ninja ZX-6R · 2024'])
const zx={...baseFilter,make:'Kawasaki',model:'Ninja ZX-6R'}
assert.equal(modelFor(bikesById.get(53)),zx.model)
assert.deepEqual(yearOptions(getResults(zx,null)),['2024','2002'])
for(const mode of ['directory','tyres','oil']){
  assert.deepEqual(getResults({...zx,mode,year:'2002'},null).map(b=>b.id),[53])
  assert.deepEqual(getResults({...zx,mode,year:'2024'},null).map(b=>b.id),[32])
  assert.deepEqual(getResults({...zx,mode,year:'2024'},[53]),[])
  assert.deepEqual(getResults({...zx,mode,year:'2024'},[53,32]).map(b=>b.id),[32])
}
const deauville=getResults({...baseFilter,make:'Honda',model:'NT650V Deauville',year:'2001'},null)
assert.equal(deauville.length,1)
assert.equal(yearLabel(deauville[0]),'1998–2005')
assert.ok(yearOptions(bikes).every(year=>/^\d{4}$/.test(year)))
for(const id of [156,223])assert.ok(!bikesById.has(id))
for(const b of bikes){
  assert.ok(['handbook','listed'].includes(b.yearBasis))
  assert.ok(b.referenceYears.length&&b.referenceYears.every(Number.isInteger),b.model)
  assert.equal(yearLabel(b).includes('handbook'),b.yearBasis==='handbook')
  assert.deepEqual(b.referenceYears,[...new Set(b.referenceYears)].sort((a,b)=>a-b))
  for(const year of b.referenceYears)assert.ok(getResults({...baseFilter,model:modelFor(b),make:b.make,year:String(year)},null).includes(b))
}
assert.equal(bikesById.get(278).model,'TMAX 530')
assert.equal(new Set(bikes.map(b=>b.make+' '+b.model)).size,bikes.length)
for(const make of makes)assert.deepEqual(find(make),getResults({...baseFilter,make},null))
assert.equal(baseFilter.sort,'make')
assert.equal(baseFilter.direction,1)
const compare = new Intl.Collator('en',{numeric:true}).compare
for (const sort of ['make','name','edition']){
  const key=sort==='name'?'model':sort
  for(const direction of [1,-1]){
    const sorted=getResults({...baseFilter,sort,direction},null)
    assert.equal(sorted.length,bikes.length)
    for(let i=1;i<sorted.length;i++){
      const a=sorted[i-1], b=sorted[i]
      assert.ok(direction*compare(a[key],b[key])<=0,sort)
      if(sort==='make'&&a.make===b.make) assert.ok(direction*compare(a.model,b.model)<=0)
    }
  }
}
const tests=new Map()
const actions={'Model search':'Search for manual','Model manual page':'Open model page','Manual download listing':'View downloads'}
assert.equal(bikesById.size,bikes.length)
for(const b of bikes) {
  assert.equal(bikesById.get(b.id),b)
  assert.deepEqual(Object.keys(b).sort(),['edition','id','library','make','model','referenceYears','source','type','url','yearBasis'])
  assert.equal(linkAction(b),actions[b.type]??'Open manual')
  assert.ok(b.url.startsWith('https://'))
  assert.ok(!b.library||b.library.startsWith('https://'))
  for(const label of [b.model,b.make+' '+b.model]) {
    const q=normalise(label)
    if(!tests.has(q)) tests.set(q,new Set())
    tests.get(q).add(b.id)
  }
}
for(const [q,expected] of tests) {
  const actual = new Set(find(q).map(b=>b.id))
  for(const id of expected)assert.ok(actual.has(id),'Missing '+id+' for '+q)
}

const memory=new Map()
globalThis.localStorage={getItem:k=>memory.get(k),setItem:(k,v)=>memory.set(k,v)}
assert.deepEqual(readLocal('saved',[]),[])
assert.ok(storeLocal('saved',[1,2,25,156,223,264]))
assert.deepEqual(getResults(baseFilter,readSaved()).map(b=>b.id),[2,25])
assert.deepEqual(readLocal('saved',[]),[2,25])
memory.set('tclocs.saved','broken json')
assert.deepEqual(readLocal('saved',[]),[])

let download
globalThis.document={createElement:tag=>{
  assert.equal(tag,'a')
  return {click(){download=this}}
}}
exportModels([bikes[0]])
assert.equal(download.download,'TCLOCS-models.csv')
const csv=await (await fetch(download.href)).text()
const [header,first]=csv.split('\r\n')
assert.equal(header,'"Make","Model / family","Reference year","Manual model / edition"')
assert.equal(first,[bikes[0].make,bikes[0].model,yearLabel(bikes[0]),bikes[0].edition].map(s=>'"'+s+'"').join(','))
console.log('Verified all 200 models, '+tests.size+' distinct searches, sorting, manual links, saved models and CSV export.')

// Bundle both inspection modules together so the tests exercise the same checklist as the app.
const inspectionCode=await build({
  stdin:{contents:"export * from './src/inspection.js'; export * from './src/checklist.js'",resolveDir:process.cwd()},
  bundle:true, write:false, format:'esm', platform:'node'
})
const {
  checklist,items,endStep,blankInspection,recordName,recordBike,counts,amended,answer,
  finish,saveRecord,validLog,exportInspection
}=await import('data:text/javascript;base64,'+Buffer.from(inspectionCode.outputFiles[0].contents).toString('base64'))

assert.equal(checklist.map(section=>section.letter).join(''),'TCLOCS')
assert.deepEqual(checklist.map(section=>section.items.length),[5,5,7,6,5,2])
assert.equal(endStep,6)
assert.equal(items.length,30)
assert.equal(new Set(items.map(item=>item.id)).size,30)
assert.equal(items.filter(item=>item.optional).length,10)
assert.deepEqual(items,checklist.flatMap(section=>section.items))

const [tyres,pressure]=items
const cables=items.find(item=>item.id==='cables')
const blank=blankInspection(bikes[0].id)
assert.equal(recordBike(blankInspection(1)),null)
assert.equal(recordName(blankInspection(264)),'Removed model #264')
assert.equal(recordName(blankInspection(401)),'Yamaha MT-03 660')
const emptyProgress={pass:0,issue:0,na:0,done:0,remaining:30}
assert.equal(recordName(blank),'BMW R 1200 GS')
assert.deepEqual(recordBike(blank),bikes[0])
assert.equal(blank.completed,null)
assert.deepEqual(counts(blank.answers),emptyProgress)
assert.strictEqual(answer(blank,tyres,'na'),blank)
assert.strictEqual(answer(blank,tyres,'other'),blank)
assert.deepEqual(counts({tyres:'na',pressure:'other',unknown:'pass'}),emptyProgress)
assert.strictEqual(finish(blank),blank)

const firstPass=answer(blank,tyres,'pass')
const issue=answer(firstPass,tyres,'issue')
const mixed=answer(answer(issue,pressure,'pass'),cables,'na')
assert.deepEqual(blank.answers,{})
assert.deepEqual(firstPass.answers,{tyres:'pass'})
assert.deepEqual(issue.answers,{tyres:'issue'})
assert.deepEqual(counts(mixed.answers),{pass:1,issue:1,na:1,done:3,remaining:27})
assert.deepEqual(counts(mixed.answers,checklist[0].items),{pass:1,issue:1,na:0,done:2,remaining:3})
for(const item of [tyres,pressure,cables]){
  const undone=answer(mixed,item,mixed.answers[item.id])
  assert.ok(!Object.hasOwn(undone.answers,item.id))
  assert.equal(counts(undone.answers).done,2)
  assert.equal(counts(mixed.answers).done,3)
}

const note='Rear tyre, cut near "rim"'
const summary='Book a service'
let draft=amended(mixed,{notes:{tyres:note},summary,mileage:'13450'})
for(const item of items.slice(0,-1)){
  if(!draft.answers[item.id]) draft=answer(draft,item,'pass')
}
assert.equal(counts(draft.answers).remaining,1)
assert.strictEqual(finish(draft),draft,'Even an optional item needs an explicit answer')
const ready=answer(draft,items.at(-1),'na')
assert.deepEqual(counts(ready.answers),{pass:27,issue:1,na:2,done:30,remaining:0})
assert.strictEqual(finish(answer(ready,pressure,'pass')).completed,null)
const ended=ready.updated+60000
const complete=finish(ready,ended)
assert.equal(complete.step,endStep)
assert.equal(complete.completed,ended)
assert.equal(complete.updated,ended)
assert.equal(ready.completed,null)
const snapshot=structuredClone(complete)
assert.strictEqual(amended(complete,{summary:'changed'}),complete)
assert.strictEqual(answer(complete,tyres,'pass'),complete)
assert.strictEqual(finish(complete,ended+1),complete)
assert.deepEqual(complete,snapshot)

const custom=amended(blankInspection(null,'Blue, "Commuter"','km'),{mileage:'601'})
assert.equal(recordBike(custom),null)
assert.equal(recordName(custom),custom.label)
assert.equal(recordName(blankInspection()),'My motorcycle')
const emptyLog=validLog(null)
const originalLog=saveRecord(emptyLog,draft)
const twoRecords=saveRecord(originalLog,custom)
const history=saveRecord(twoRecords,complete)
assert.deepEqual(emptyLog,{current:null,records:[]})
assert.deepEqual(twoRecords.records,[custom,draft])
assert.deepEqual(history,{current:complete.id,records:[complete,custom]})
assert.ok(storeLocal('inspections',history))
assert.deepEqual(validLog(readLocal('inspections',null)),history)
assert.deepEqual(validLog({...history,records:[null,{},...history.records]}),history)

async function inspectionCSV(record){
  exportInspection(record)
  const text=await (await fetch(download.href)).text()
  const lines=text.split('\r\n')
  assert.equal(lines.length,31)
  assert.equal(lines.shift(),'"Motorcycle","Status","Started (UTC)","Completed (UTC)","Odometer","Units","Section","Check","Result","Item notes","Inspection notes"')
  return lines
}
const inspectionRows=await inspectionCSV(complete)
assert.match(download.download,/^TCLOCS-inspection-bmwr1200gs-.*\.csv$/)
const quotedRow=fields=>fields.map(value=>'"'+String(value).replaceAll('"','""')+'"').join(',')
const metadata=['BMW R 1200 GS','Completed',new Date(blank.started).toISOString(),new Date(ended).toISOString(),'13450','mi']
assert.equal(inspectionRows[0],quotedRow([...metadata,'Tyres and wheels','Tyre condition','Issue',note,summary]))
assert.equal(inspectionRows[1],quotedRow([...metadata,'Tyres and wheels','Tyre pressures','Pass','',summary]))
assert.equal(inspectionRows[7],quotedRow([...metadata,'Controls','Control cables','N/A','',summary]))
const customRows=await inspectionCSV(custom)
assert.match(download.download,/^TCLOCS-inspection-bluecommuter-.*\.csv$/)
assert.equal(customRows[0],quotedRow([custom.label,'Draft',new Date(custom.started).toISOString(),'','601','km','Tyres and wheels','Tyre condition','Unchecked','','']))
assert.ok(customRows.every(row=>row.endsWith('"Unchecked","",""')))
console.log('Verified six TCLOCS sections and 30 checks, progress, undo, completion, history and inspection exports.')

// Check the tyre reference independently of any one manual's layout.
const specBundle=await build({
  stdin:{contents:"export * from './src/tyreData.js'; export * from './src/data.js'",resolveDir:process.cwd()},
  bundle:true,write:false,format:'esm',platform:'node'
})
const spec=await import('data:text/javascript;base64,'+Buffer.from(specBundle.outputFiles[0].contents).toString('base64'))
const lookup=(id)=>spec.tyreData(spec.bikesById.get(id))
const tyreMatches=coverage=>spec.getResults({...baseFilter,mode:'tyres',coverage},null)
const tyreRows=spec.tyreCSV(bikes)
const completePair=table=>!!table?.length && table.every(row=>row[1]!=='—'&&row[2]!=='—')
for (const bike of bikes){
  const v=spec.tyreData(bike)
  assert.ok(v,bike.model)
  if(v.p||v.t||v.wear){
    assert.ok(v.ref&&v.url&&new URL(v.url).protocol==='https:'&&spec.tyreScope(bike),bike.model)
  }else assert.ok(v.reason,bike.model)
  for(const [field,unit] of [['p',/kpa|psi|bar|kgf?\/cm²|atm/i],['t',/mm|in\b|″/i]]){
    for(const row of v[field]||[]){
      assert.equal(row.length,3)
      assert.ok(row[0]&&row.slice(1).some(value=>value!=='—'))
      for(const value of row.slice(1)){
        if(value==='—')assert.ok(v.reason||v.note)
        else assert.ok(unit.test(value)&&/\d/.test(value),bike.model+' '+value)
      }
    }
  }
}
assert.equal(tyreMatches('both').length,173)
assert.equal(tyreMatches('both').length+tyreMatches('missing').length,bikes.length)
assert.equal(tyreMatches('none').length,0)
assert.equal(tyreMatches('wear').length,23)
assert.equal(bikes.filter(b=>completePair(spec.tyreData(b).p)).length,195)
assert.equal(bikes.filter(b=>completePair(spec.tyreData(b).t)).length,177)
assert.equal(tyreRows.length,1+bikes.reduce((n,b)=>n+(spec.tyreData(b).p?.length||1)+(spec.tyreData(b).t?.length||1),0))
assert.ok(tyreRows.every(r=>r.length===11))
assert.deepEqual(lookup(401).p[0],['Cold, 0–90 kg','210 kPa (30 psi)','230 kPa (33 psi)'])
assert.deepEqual(lookup(401).t[0],['Minimum','1.6 mm','1.6 mm'])
assert.equal(lookup(278).p[1][2],'280 kPa (41 psi)')
assert.equal(lookup(176).p[0][2],'—')
for(const id of [379,389,396,398])assert.ok(!lookup(id).p&&lookup(id).reason.includes('conflict'))
console.log('Checked all 200 tyre records, references, numeric units, load conditions, incomplete entries, coverage filters and CSV rows.')

// Oil recommendations are tied to the same stable IDs as the manuals.
const oilBundle=await build({
  stdin:{contents:"export * from './src/oilData.js'; export * from './src/data.js'; export {default as oils} from './src/oil.json'",resolveDir:process.cwd()},
  bundle:true,write:false,format:'esm',platform:'node'
})
const oil=await import('data:text/javascript;base64,'+Buffer.from(oilBundle.outputFiles[0].contents).toString('base64'))
assert.deepEqual(Object.keys(oil.oils).map(Number),bikes.map(b=>b.id).sort((a,b)=>a-b))
const byGrade=(coverage,make='')=>oil.getResults({...baseFilter,mode:'oil',coverage,make},null)
assert.equal(byGrade('').length,bikes.length)
const oilRows=oil.oilCSV(bikes)
assert.equal(oilRows.length,bikes.length+1)
for(const [n,bike] of bikes.entries()){
  const {scope,grade,spec:quality,ref,url,other}=oil.oilData(bike)
  assert.ok(scope && quality && ref && new URL(url).protocol==='https:',bike.model)
  assert.match(grade,/^SAE \d{1,2}W-\d{2}( or \d{1,2}W-\d{2})*$/)
  if(other)assert.ok(other.ref && new URL(other.url).protocol==='https:')
  assert.equal(oilRows[n+1].length,oilRows[0].length)
  assert.deepEqual(oilRows[n+1].slice(0,5),[bike.make,bike.model,scope,grade,quality])
  assert.deepEqual(oilRows[n+1].slice(7),[ref,other?.ref])
  for(const g of grade.slice(4).split(' or '))assert.ok(oil.oilOptions[g]&&oil.matchOil(bike,g))
}
// Keep page references in exported data and manual links in the inspection UI.
exportModels(bikes)
assert.doesNotMatch(await (await fetch(download.href)).text(),/https?:\/\//i)
for(const rows of [tyreRows,oilRows])assert.doesNotMatch(JSON.stringify(rows),/https?:\/\//i)
for(const grade of Object.keys(oil.oilOptions)){
  const exact=bikes.filter(b=>oil.oilData(b).grade.slice(4).split(' or ').includes(grade))
  assert.deepEqual(new Set(byGrade(grade).map(b=>b.id)),new Set(exact.map(b=>b.id)))
}
assert.deepEqual(byGrade('0W-30','BMW'),[])
assert.ok(byGrade('5W-40','BMW').some(b=>b.id===2))
assert.equal(oil.oils[53].scope,lookup(53).scope)
assert.equal(oil.oils[53].url,lookup(53).url)
assert.equal(oil.oils[279].grade,'SAE 5W-40 or 10W-50')
assert.equal(oil.oils[345].grade,'SAE 10W-30')
for(const id of [114,252]){
  assert.equal(oil.oils[id].grade,'SAE 10W-40')
  assert.match(oil.oils[id].note,/conflict/i)
}
assert.equal(oil.oils[176].other.url.includes('Novecento'),true)
oil.exportOil([bikes[0]])
assert.equal(download.download,'TCLOCS-engine-oil.csv')
const oilOut=await (await fetch(download.href)).text()
assert.equal(oilOut.split('\r\n').length,2)
assert.ok(oilOut.includes(oil.oils[2].ref))
assert.doesNotMatch(oilOut,/https?:\/\//i)
console.log('Verified engine oil recommendations, grade filters, handbook references and CSV export for every model.')
