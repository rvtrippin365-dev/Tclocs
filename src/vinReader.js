import BinaryBitmap from '@zxing/library/esm/core/BinaryBitmap'
import HybridBinarizer from '@zxing/library/esm/core/common/HybridBinarizer'
import RGBLuminanceSource from '@zxing/library/esm/core/RGBLuminanceSource'
import Code128Reader from '@zxing/library/esm/core/oned/Code128Reader'
import Code39Reader from '@zxing/library/esm/core/oned/Code39Reader'
import QRCodeReader from '@zxing/library/esm/core/qrcode/QRCodeReader'
import {createWorker} from 'tesseract.js'
import {scannedVIN} from './vin'

// Downsample oversized photos before decoding. The camera target uses the middle
// of the video, so text above or below the frame doesn't become part of the VIN.
export function capture(source,live=false){
  const w=source.videoWidth||source.naturalWidth, h=source.videoHeight||source.naturalHeight
  if(!w||!h)throw new Error('Image not ready')
  const crop=live?Math.min(h,w*.32):h
  const scale=Math.min(1,(live?1440:2100)/Math.max(w,crop))
  const canvas=document.createElement('canvas')
  canvas.width=Math.round(w*scale)
  canvas.height=Math.round(crop*scale)
  const ctx=canvas.getContext('2d',{willReadFrequently:true})
  ctx.fillStyle='white'
  ctx.fillRect(0,0,canvas.width,canvas.height)
  ctx.drawImage(source,0,(h-crop)/2,w,crop,0,0,canvas.width,canvas.height)
  return canvas
}

export async function photoCanvas(file){
  if(file.size>25*1024*1024)throw new Error('Photo too large')
  const url=URL.createObjectURL(file)
  try{
    const img=new Image()
    img.src=url
    await img.decode()
    return capture(img)
  }finally{ URL.revokeObjectURL(url) }
}

let nativeDetector
export async function readBarcode(canvas,live=false){
  if(nativeDetector===undefined){
    nativeDetector=null
    if('BarcodeDetector' in window){
      try{nativeDetector=new window.BarcodeDetector()}catch{}
    }
  }
  if(nativeDetector){
    try{
      const results=await nativeDetector.detect(canvas)
      const vin=scannedVIN(results.map(r=>r.rawValue).join('\n'))
      if(vin)return vin
    }catch{nativeDetector=null}
  }
  const {width,height}=canvas
  const pixels=canvas.getContext('2d').getImageData(0,0,width,height).data
  const grey=new Uint8ClampedArray(width*height)
  for(let i=0,j=0;i<grey.length;i++,j+=4)grey[i]=(pixels[j]+2*pixels[j+1]+pixels[j+2])>>2
  const bitmap=new BinaryBitmap(new HybridBinarizer(new RGBLuminanceSource(grey,width,height)))
  for(const reader of [new Code128Reader(),new Code39Reader(),new QRCodeReader()]){
    try{
      const vin=scannedVIN(reader.decode(bitmap).getText())
      if(vin)return vin
    }catch{/* A frame without a readable code is normal. */}
  }
  // Labels in uploaded photos may be well off centre.
  if(!live){
    for(const reader of [new Code128Reader(),new Code39Reader()]){
      for(let y=0;y<height;y+=Math.max(3,Math.floor(height/55))){
        try{
          const vin=scannedVIN(reader.decodeRow(y,bitmap.getBlackRow(y,null)).getText())
          if(vin)return vin
        }catch{}
      }
    }
  }
  return ''
}

// Fetch pinned OCR files only when the user requests text recognition.
// No camera, image or VIN data is sent with these requests.
const assets=[
  ['tesseract.js@7.0.0/dist/worker.min.js','V2t99+M5PhN+UYSTV8mttT/nrBu2m/oGzz1hUg8YLG0='],
  ['tesseract.js-core@7.0.0/tesseract-core-lstm.wasm.js','7vX4svjiDhUGgLIK2uxKYLq6/uOtvoqUWDyB/uRuhoA='],
  ['@tesseract.js-data/eng@1.0.0/4.0.0_best_int/eng.traineddata.gz','RbTLNGckrBd08cNvQvGCuIe82yjr5j5v/5CsQfP8/5E=']
]
async function loadReader(signal){
  const [script,core,data]=await Promise.all(assets.map(async ([path,hash])=>{
    const response=await fetch('https://cdn.jsdelivr.net/npm/'+path,{
      signal,integrity:'sha256-'+hash,credentials:'omit',referrerPolicy:'no-referrer',cache:'force-cache'
    })
    if(!response.ok)throw new Error('Could not load reader')
    return new Uint8Array(await response.arrayBuffer())
  }))
  const blobURL=bytes=>URL.createObjectURL(new Blob([bytes],{type:'application/javascript'}))
  const workerPath=blobURL(script),corePath=blobURL(core)
  const lang=URL.createObjectURL(new Blob([data],{type:'application/octet-stream'}))
  try{
    // A .js suffix tells Tesseract the blob is the actual core, not a directory.
    // Put the filename the worker appends in the fragment of our language blob.
    return await createWorker('eng',1,{
      workerPath,workerBlobURL:false,langPath:lang+'#',corePath:corePath+'#core.js',cacheMethod:'none',errorHandler:()=>{}
    },{load_system_dawg:'0',load_freq_dawg:'0'})
  }finally{
    URL.revokeObjectURL(workerPath)
    URL.revokeObjectURL(corePath)
    URL.revokeObjectURL(lang)
  }
}

export async function readText(canvas,signal,onReady){
  let worker
  const stopped=new Promise((_,reject)=>{
    signal.addEventListener('abort',()=>reject(new Error('Stopped')),{once:true})
  })
  const recognise=async()=>{
    worker=await loadReader(signal)
    if(signal.aborted){await worker.terminate();return ''}
    onReady()
    await worker.setParameters({tessedit_char_whitelist:'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',tessedit_pageseg_mode:'11'})
    const read=async image=>scannedVIN((await worker.recognize(image)).data.text,true)
    const vin=await read(canvas)
    if(vin||signal.aborted)return vin
    await worker.setParameters({tessedit_pageseg_mode:'7'})
    return read(canvas)
  }
  try{return await Promise.race([recognise(),stopped])}
  finally{if(worker)await worker.terminate()}
}
