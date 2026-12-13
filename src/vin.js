// A VIN is 17 characters. I, O and Q are excluded by ISO 3779.
export function normaliseVIN(text){
  return text.toUpperCase().trim().replace(/^VIN(?:\s*[:#-]\s*|\s+)/,'').replace(/[\s*-]/g,'')
}
export const validVIN=vin=>/^[A-HJ-NPR-Z1-9][A-HJ-NPR-Z0-9]{12}\d{4}$/.test(vin)&&!/^([A-Z0-9])\1+$/.test(vin)

// Never silently repair ambiguous OCR characters in a typed or barcoded VIN.
export function scannedVIN(text,ocr=false){
  const upper=text.toUpperCase()
  const candidates=new Set()
  for(const line of upper.split(/\r?\n/)){
    const clean=line.replace(/^\s*VIN(?:\s*(?:NO\.?|NUMBER))?[\s:#*-]*/,'')
    for(const s of [clean,...clean.split(/[^A-Z0-9]+/)]){
      let vin=normaliseVIN(s)
      if(ocr)vin=vin.replace(/[OQ]/g,'0').replace(/I/g,'1')
      if(validVIN(vin))candidates.add(vin)
    }
  }
  return candidates.size===1?[...candidates][0]:''
}

// Some markets do not use the North American position-nine check digit.
export function checksumMatches(vin){
  if(!validVIN(vin))return false
  const letters='ABCDEFGHJKLMNPRSTUVWXYZ'
  const weights=[8,7,6,5,4,3,2,10,0,9,8,7,6,5,4,3,2]
  const value=[...vin].reduce((acc,c,i)=>acc+weights[i]*Number(/\d/.test(c)?c:'12345678123457923456789'[letters.indexOf(c)]),0)%11
  return vin[8]===(value===10?'X':String(value))
}

// vPIC accepts partial VIN patterns. Omit the check digit and all serial digits.
export function vinPattern(vin){
  if(!validVIN(vin))throw new Error('Invalid VIN')
  return vin.slice(0,8)+'*'+vin.slice(9,11)
}

export async function decodeVIN(vin,signal){
  const response=await fetch('https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues/'+vinPattern(vin)+'?format=json',{
    signal,credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store',redirect:'error'
  })
  if(!response.ok)throw new Error('Decoder unavailable')
  const row=(await response.json())?.Results?.[0]
  if(!row||typeof row!=='object')throw new Error('No decoder response')
  return row
}

// Optional, per-browser pairing. No VIN or image is written to the inspection log.
export async function pairingKey(vin){
  if(!globalThis.crypto?.subtle||!validVIN(vin))return null
  const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(vin))
  return 'tclocs.vin.v1.'+[...new Uint8Array(digest)].map(b=>b.toString(16).padStart(2,'0')).join('')
}
