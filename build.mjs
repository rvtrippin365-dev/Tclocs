import {build} from 'esbuild'
import fs from 'node:fs'
import path from 'node:path'
import {zipSync} from 'fflate'

const notices = ['@zxing/library', 'ts-custom-error', 'tesseract.js', 'regenerator-runtime', 'react', 'react-dom', 'scheduler', 'lucide-react', '@fontsource/exo-2', '@fontsource/barlow-condensed', '@fontsource-variable/inter'].map(pkg => {
  return pkg + '\n' + fs.readFileSync('node_modules/'+pkg+(pkg==='tesseract.js'?'/LICENSE.md':'/LICENSE'),'utf8')
}).join('\n\n')

function asset(filename) {
  const ext = path.extname(filename).slice(1)
  const mime = {png:'image/png',svg:'image/svg+xml'}[ext]
  return 'data:' + mime + ';base64,' + fs.readFileSync(filename).toString('base64')
}
const logos = Object.fromEntries(fs.readdirSync('assets/logos').filter(name=>/\.(png|svg)$/.test(name)).map(name=>[path.parse(name).name,asset('assets/logos/'+name)]))
let result=await build({
  entryPoints:['src/main.jsx'], outdir:'site', bundle:true, write:false, minify:true,
  target:'es2020',format:'iife',jsx:'automatic',legalComments:'inline',
  loader:{'.webp':'dataurl','.woff2':'dataurl'},
  define:{'process.env.NODE_ENV':'"production"'},
  plugins:[{name:'assets',setup(b){
    b.onResolve({filter:/^app-assets$/},()=>({path:'app-assets',namespace:'inline'}))
    b.onLoad({filter:/.*/,namespace:'inline'},()=>({loader:'json',contents:JSON.stringify({logos})}))
  }}]
})
const js=result.outputFiles.find(r=>r.path.endsWith('.js')).text.replace(/<\/script/gi,'<\\/script')
const css=result.outputFiles.find(r=>r.path.endsWith('.css')).text
const mark='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#141414"/><path fill="#ff601c" d="M2 31 12 9h5L7 31Zm8 0L20 9h6L16 31Zm9 0L29 9h9L28 31Z"/></svg>'
const html=`<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#ffffff">
<meta name="description" content="Follow a T-CLOCS pre-ride inspection and find motorcycle manuals, tyre specifications and engine oil grades by make, model and year.">
<title>TCLOCS · Motorcycle Directory</title>
<link rel="icon" href="data:image/svg+xml,${encodeURIComponent(mark)}">
<style>${css}</style>
<!-- Libraries and fonts
${notices.replaceAll('--','- -')}
-->
</head>
<body><div id="root"></div><noscript>Please enable JavaScript to search the TCLOCS directory.</noscript>
<script>${js}</script></body></html>`
fs.mkdirSync('site',{recursive:true})
// GitHub Pages serves the repository root. Keep existing /site/ links working too.
fs.writeFileSync('index.html',html)
fs.writeFileSync('site/index.html',html)
const files = ['README.md','serve.mjs','test.mjs','test-vin-match.mjs','test-vin.mjs','build.mjs','package.json','package-lock.json','site/index.html']
files.push('assets/data.json','assets/ride.webp','assets/logos-sources.json')
for (const folder of ['assets/logos','src']) {
  for (const file of fs.readdirSync(folder,{recursive:true})) {
    const key=path.join(folder,file)
    if(fs.statSync(key).isFile()) files.push(key)
  }
}
const zipEntries=Object.fromEntries(files.map(file=>['TCLOCS/'+file,fs.readFileSync(file)]))
zipEntries['TCLOCS/THIRD-PARTY-NOTICES.txt']=Buffer.from(notices)
fs.writeFileSync('site/TCLOCS-source.zip',zipSync(zipEntries))
console.log('Built TCLOCS', Math.round(Buffer.byteLength(html)/1024),'KB,',Object.keys(logos).length,'brand marks')
