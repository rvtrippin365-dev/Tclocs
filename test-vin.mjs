import assert from 'node:assert/strict'
import {build} from 'esbuild'
const code=await build({entryPoints:['src/vin.js'],bundle:true,write:false,format:'esm',platform:'node'})
const {normaliseVIN,validVIN,checksumMatches,scannedVIN,decodeVIN,vinPattern,pairingKey}=await import('data:text/javascript;base64,'+Buffer.from(code.outputFiles[0].contents).toString('base64'))
const sample='JH2PC40J1RK999999'
for(const vin of [sample,'WB10J9307LZ999999','JYARM06EXHA999999','JYARN66E8RA999999']){
  assert.equal(vin.length,17)
  assert.ok(validVIN(vin))
  assert.ok(checksumMatches(vin))
  assert.equal(scannedVIN('*'+vin+'*'),vin)
}
assert.equal(normaliseVIN('  vin: jh2pc40j1 rk999999 '),sample)
assert.equal(scannedVIN('Frame label\nVIN: '+sample+'\nHonda'),sample)
assert.equal(scannedVIN(sample.replace('0','O'),true),sample)
assert.equal(scannedVIN(sample.replace('0','O')),'')
assert.equal(scannedVIN(sample+'\nWB10J9307LZ999999'),'')
assert.ok(!checksumMatches(sample.replace('1','2')))
for(const invalid of [sample.slice(1),sample+'1','A'.repeat(17),'1'.repeat(17),sample.replace('9','Q'),sample.replace('0','I'),sample.replace('0','O')]){
  assert.ok(!validVIN(invalid))
  assert.throws(()=>vinPattern(invalid))
}
assert.equal(vinPattern(sample),'JH2PC40J*RK')
const key=await pairingKey(sample)
assert.ok(!key.includes(sample)&&key===await pairingKey(sample))
assert.notEqual(key,await pairingKey('JH2PC40J1RK999998'))
let calls=0
globalThis.fetch=async (url,options)=>{
  calls++
  assert.equal(url,'https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues/JH2PC40J*RK?format=json')
  assert.equal(options.credentials,'omit')
  assert.equal(options.referrerPolicy,'no-referrer')
  return {ok:true,json:async()=>({Results:[{Model:'CBR600RR'}]})}
}
await assert.rejects(decodeVIN('invalid'))
assert.equal(calls,0)
assert.equal((await decodeVIN(sample)).Model,'CBR600RR')
assert.equal(calls,1)
console.log('Verified VIN text and barcode parsing, check digits, local fingerprints and masked lookup.')
