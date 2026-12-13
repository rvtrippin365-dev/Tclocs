import assert from 'node:assert/strict'
import {build} from 'esbuild'

const code = await build({entryPoints:['src/data.js'], bundle:true, write:false, format:'esm',platform:'node'})
const {bikes,bikesById,baseFilter,getResults,modelFor,yearOptions,yearLabel,makes,isDirect,normalise,linkAction,readLocal,storeLocal}=await import('data:text/javascript;base64,'+Buffer.from(code.outputFiles[0].contents).toString('base64'))
const find = query=>getResults({...baseFilter,query})
assert.equal(bikes.length,187)
assert.equal(makes.length,13)
assert.equal(new Set(bikes.map(b=>b.type)).size,6)
assert.equal(bikes.filter(b=>b.library).length,162)
assert.equal(bikes.filter(isDirect).length,167)
assert.ok(!('type' in baseFilter))
assert.equal(getResults(baseFilter).length,bikes.length)
assert.equal(bikes.filter(b=>b.type==='Model search').length,0)
assert.equal(getResults({...baseFilter,make:'Honda'}).length,25)
assert.equal(find('this-is-not-a-motorcycle').length,0)
for(const [q,id] of Object.entries({'R 1200 R':321,'Yamaha MT07':25,'NT650V Deauville':203,'MT-03':401,'TMAX 530':278})){
  assert.deepEqual(find(q).map(b=>b.id),[id],q)
}
assert.deepEqual(find('Ninja ZX-6R').map(b=>b.model),['Ninja ZX-6R · 2002','Ninja ZX-6R · 2024'])
const zx={...baseFilter,make:'Kawasaki',model:'Ninja ZX-6R'}
assert.equal(modelFor(bikesById.get(53)),zx.model)
assert.deepEqual(yearOptions(getResults(zx)),['2024','2002'])
assert.deepEqual(getResults({...zx,year:'2002'}).map(b=>b.id),[53])
assert.deepEqual(getResults({...zx,year:'2024'}).map(b=>b.id),[32])
const deauville=getResults({...baseFilter,make:'Honda',model:'NT650V Deauville',year:'2001'})
assert.equal(deauville.length,1)
assert.equal(yearLabel(deauville[0]),'1999–2005')
assert.ok(yearOptions(bikes).every(year=>/^\d{4}$/.test(year)))
for(const id of [21,30,36,90,156,163,176,184,223,254,275,298,324,331,380,398])assert.ok(!bikesById.has(id))
for(const b of bikes){
  assert.ok(['handbook','listed'].includes(b.yearBasis))
  assert.ok(b.referenceYears.length&&b.referenceYears.every(Number.isInteger),b.model)
  assert.equal(yearLabel(b).includes('handbook'),b.yearBasis==='handbook')
  assert.deepEqual(b.referenceYears,[...new Set(b.referenceYears)].sort((a,b)=>a-b))
  for(const year of b.referenceYears)assert.ok(getResults({...baseFilter,model:modelFor(b),make:b.make,year:String(year)}).includes(b))
}
assert.equal(bikesById.get(278).model,'TMAX 530')
assert.equal(new Set(bikes.map(b=>b.make+' '+b.model)).size,bikes.length)
for(const make of makes)assert.deepEqual(find(make),getResults({...baseFilter,make}))
assert.equal(baseFilter.sort,'make')
assert.equal(baseFilter.direction,1)
const compare = new Intl.Collator('en',{numeric:true}).compare
for (const sort of ['make','name','edition']){
  const key=sort==='name'?'model':sort
  for(const direction of [1,-1]){
    const sorted=getResults({...baseFilter,sort,direction})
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
assert.equal(readLocal('dark',false),false)
assert.ok(storeLocal('dark',true))
assert.equal(readLocal('dark',false),true)
memory.set('tclocs.dark','broken json')
assert.equal(readLocal('dark',false),false)

console.log('Verified all '+bikes.length+' models, '+tests.size+' distinct searches, sorting, manual links and display preferences.')

// Bundle both inspection modules together so the tests exercise the same checklist as the app.
const inspectionCode=await build({
  stdin:{contents:"export * from './src/inspection.js'; export * from './src/checklist.js'",resolveDir:process.cwd()},
  bundle:true, write:false, format:'esm', platform:'node'
})
const {
  checklist,items,endStep,blankInspection,recordName,recordBike,counts,amended,answer,
  finish,saveRecord,validLog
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
assert.ok(!Object.hasOwn(blank,'mileage')&&!Object.hasOwn(blank,'unit'))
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
let draft=amended(mixed,{notes:{tyres:note},summary})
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

const custom=blankInspection(null,'Blue, "Commuter"')
assert.equal(recordBike(custom),null)
assert.equal(recordName(custom),custom.label)
assert.equal(recordName(blankInspection()),'My motorcycle')
const emptyLog=validLog(null)
const legacyDraft={...draft,mileage:'13450',unit:'km'}
const resumed=validLog({current:draft.id,records:[legacyDraft]}).records[0]
assert.deepEqual(resumed.answers,draft.answers)
assert.deepEqual(resumed.notes,draft.notes)
assert.equal(resumed.summary,summary)
const originalLog=saveRecord(emptyLog,draft)
const twoRecords=saveRecord(originalLog,custom)
const history=saveRecord(twoRecords,complete)
assert.deepEqual(emptyLog,{current:null,records:[]})
assert.deepEqual(twoRecords.records,[custom,draft])
assert.deepEqual(history,{current:complete.id,records:[complete,custom]})
assert.ok(storeLocal('inspections',history))
assert.deepEqual(validLog(readLocal('inspections',null)),history)
assert.deepEqual(validLog({...history,records:[null,{},...history.records]}),history)

console.log('Verified six TCLOCS sections and 30 checks, progress, undo, completion and local storage.')

// Check the tyre reference independently of any one manual's layout.
const specBundle=await build({
  stdin:{contents:"export * from './src/tyreData.js'; export {default as tyres} from './src/tyres.json'; export * from './src/data.js'",resolveDir:process.cwd()},
  bundle:true,write:false,format:'esm',platform:'node'
})
const spec=await import('data:text/javascript;base64,'+Buffer.from(specBundle.outputFiles[0].contents).toString('base64'))
assert.deepEqual(Object.keys(spec.tyres).map(Number),bikes.map(b=>b.id).sort((a,b)=>a-b))
const lookup=(id,year)=>spec.tyreData(spec.bikesById.get(id),year)
const completePair=table=>!!table?.length && table.every(row=>row[1]!=='—'&&row[2]!=='—')
for (const bike of bikes)for(const year of bike.referenceYears){
  const v=spec.tyreData(bike,year)
  assert.ok(v,bike.model)
  if(v.p||v.t||v.wear){
    assert.ok(v.ref&&v.url&&new URL(v.url).protocol==='https:'&&spec.tyreScope(bike,year),bike.model)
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
const tyreSpecs=bikes.map(b=>spec.tyreData(b,b.referenceYears[0]))
assert.equal(tyreSpecs.filter(v=>completePair(v.p)&&completePair(v.t)).length,162)
assert.ok(tyreSpecs.every(v=>v.p||v.t))
assert.equal(tyreSpecs.filter(v=>v.wear&&!v.t).length,22)
assert.equal(tyreSpecs.filter(v=>completePair(v.p)).length,184)
assert.equal(tyreSpecs.filter(v=>completePair(v.t)).length,165)
assert.deepEqual(lookup(401).p[0],['Cold, 0–90 kg','210 kPa (30 psi)','230 kPa (33 psi)'])
assert.deepEqual(lookup(401).t[0],['Minimum','1.6 mm','1.6 mm'])
assert.equal(lookup(278).p[1][2],'280 kPa (41 psi)')
assert.equal(lookup(402).p[0][2],'250 kPa (2.5 bar)')
assert.equal(lookup(203),undefined)
assert.equal(lookup(203,1999).p[0][1],'2.50 kg/cm²')
assert.equal(lookup(203,2004).p[0][1],'250 kPa')
for(const id of [379,389,396])assert.ok(!lookup(id).p&&lookup(id).reason.includes('conflict'))
console.log('Checked all '+bikes.length+' tyre records, references, numeric units, load conditions and incomplete entries.')

// Oil recommendations are tied to the same stable IDs as the manuals.
const oilBundle=await build({
  stdin:{contents:"export * from './src/oilData.js'; export * from './src/data.js'; export {default as oils} from './src/oil.json'",resolveDir:process.cwd()},
  bundle:true,write:false,format:'esm',platform:'node'
})
const oil=await import('data:text/javascript;base64,'+Buffer.from(oilBundle.outputFiles[0].contents).toString('base64'))
assert.deepEqual(Object.keys(oil.oils).map(Number),bikes.map(b=>b.id).sort((a,b)=>a-b))
for(const bike of bikes)for(const year of bike.referenceYears){
  const {scope,grade,spec:quality,ref,url,other}=oil.oilData(bike,year)
  assert.ok(scope && quality && ref && new URL(url).protocol==='https:',bike.model)
  assert.match(grade,/^SAE \d{1,2}W-\d{2}( or \d{1,2}W-\d{2})*$/)
  if(other)assert.ok(other.ref && new URL(other.url).protocol==='https:')
}
assert.equal(oil.oils[53].scope,lookup(53).scope)
assert.equal(oil.oils[53].url,lookup(53).url)
assert.equal(oil.oils[279].grade,'SAE 5W-40 or 10W-50')
assert.equal(oil.oils[345].grade,'SAE 10W-30')
for(const id of [114,252]){
  assert.equal(oil.oils[id].grade,'SAE 10W-40')
  assert.match(oil.oils[id].note,/conflict/i)
}
assert.ok(oil.oils[402].url.includes('Novecento'))
assert.equal(oil.oilData(bikesById.get(203)),undefined)
console.log('Verified engine oil recommendations and handbook references for every model.')

// Keep maintenance figures tied to a specific bike, handbook and fastener.
const torqueBundle=await build({
  stdin:{contents:"export * from './src/torqueData.js'; export {default as torques} from './src/torque.json'",resolveDir:process.cwd()},
  bundle:true,write:false,format:'esm',platform:'node'
})
const {torques,torqueData,torqueSource,needsMaintenanceYear}=await import('data:text/javascript;base64,'+Buffer.from(torqueBundle.outputFiles[0].contents).toString('base64'))
assert.deepEqual(Object.keys(torques).map(Number),bikes.map(b=>b.id).sort((a,b)=>a-b))
assert.equal(torqueData(null),undefined)
assert.equal(torqueData({id:156}),undefined)
let totalRows=0
for(const bike of bikes){
  const entry=torques[bike.id]
  assert.equal(needsMaintenanceYear(bike),!!entry.editions)
  if(entry.editions){
    assert.equal(torqueData(bike),undefined)
    const years=entry.editions.flatMap(d=>d.years)
    assert.ok(years.length && new Set(years).size===years.length)
    assert.deepEqual(years.sort((a,b)=>a-b),bike.referenceYears)
    for(const year of years){
      const book=torqueData(bike,year).url
      assert.equal(oil.oilData(bike,year).url.split('#')[0],book)
      assert.equal(spec.tyreSource(bike,year).split('#')[0],book)
    }
  }
  for(const data of entry.editions||[entry]){
    assert.ok(data.scope&&data.rows.length&&new URL(data.url).protocol==='https:',bike.model)
    if(data.kind){
      assert.equal(data.kind,'variant')
      assert.ok(data.note)
    }
    for(const year of data.years||bike.referenceYears)assert.equal(torqueData(bike,String(year)),data)
    const labels=new Set()
    for(const row of data.rows){
      assert.ok(row.part&&row.ref&&!labels.has(row.part.toLowerCase()),bike.model+' '+row.part)
      labels.add(row.part.toLowerCase())
      assert.match(row.nm,/^\d+(?:\.\d+)?(?:–\d+(?:\.\d+)?)?$/)
      const [low,high=low]=row.nm.split('–').map(Number)
      assert.ok(low>0&&high>=low)
      const original=new URL(row.url||data.url)
      assert.equal(original.protocol,'https:')
      if(row.ref.startsWith('PDF p. '))original.hash='page='+row.ref.slice(7)
      if(row.ref.startsWith('ManualsLib p. ')){
        original.searchParams.set('page',row.ref.split(' ').at(-1))
        original.hash='manual'
      }
      assert.equal(torqueSource(data,row),original.href)
      totalRows++
    }
  }
}
const torqueFor=(id,part,year)=>torqueData(bikesById.get(id),year)?.rows.find(r=>r.part===part)?.nm
assert.equal(torqueFor(202,'Engine drain plug'),'12')
assert.equal(torqueFor(202,'Oil tank drain plug'),'15')
assert.equal(torqueFor(32,'Rear axle nut'),'130')
assert.equal(torqueFor(53,'Rear axle nut'),'125')
assert.equal(torqueFor(25,'Rear axle nut'),'105')
assert.equal(torqueFor(218,'Front axle bolt · 101 Scout'),'80')
assert.equal(torqueFor(218,'Front axle bolt · Classic, Bobber, Super and Sport Scout'),'70')
assert.equal(torqueData(bikesById.get(203),'1998'),undefined)
assert.equal(torqueFor(203,'Engine oil drain plug',2001),'34')
assert.equal(torqueFor(203,'Engine oil drain plug',2005),'29')
assert.ok(!torques[402].rows.some(row=>/drain plug/i.test(row.part)))
console.log('Checked '+totalRows+' torque entries, editions, units, restrictions and source links for '+bikes.length+' bikes.')
