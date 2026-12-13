import http from 'node:http'
import {readFile} from 'node:fs/promises'
import {gzipSync} from 'node:zlib'

const server=http.createServer(async(req,res)=>{
  const route=req.url.split('?')[0]
  const source=route==='/TCLOCS-source.zip'
  if ((!source && !['/','/index.html','/TCLOCS.html'].includes(route))||!['GET','HEAD'].includes(req.method)) {
    res.writeHead(404); res.end('Not found'); return
  }
  try {
    const file=await readFile(new URL(source?'site/TCLOCS-source.zip':'site/index.html',import.meta.url))
    const gzip=!source && req.headers['accept-encoding']?.includes('gzip')
    const body=gzip?gzipSync(file):file
    res.writeHead(200, {
      'Content-Type':source?'application/zip':'text/html; charset=utf-8',
      'Cache-Control':'private, no-cache',
      'Content-Length':body.length,
      'Referrer-Policy':'no-referrer',
      'X-Content-Type-Options':'nosniff',
      ...(route==='/TCLOCS.html'?{'Content-Disposition':'attachment; filename="TCLOCS.html"'}:{}),
      ...(source?{'Content-Disposition':'attachment; filename="TCLOCS-source.zip"'}:{}),
      ...(gzip?{'Content-Encoding':'gzip','Vary':'Accept-Encoding'}:{})
    })
    res.end(req.method==='GET'?body:undefined)
  } catch { res.writeHead(503); res.end('Build the app with npm run build first.') }
})
server.listen(process.env.PORT||3000,'0.0.0.0',()=>console.log('TCLOCS is running on port',server.address().port))
