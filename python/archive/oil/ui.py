from pathlib import Path
import os,json,re
os.chdir(Path(__file__).resolve().parents[1]/'app')
def edit(filename,*changes):
 p=Path(filename)
 s=p.read_text()
 for a,b in changes:
  assert a in s,(p,a)
  s=s.replace(a,b)
 p.write_text(s)
p=Path('assets/data.json')
d=json.loads(p.read_text())
b=next(b for b in d['bikes'] if b['id']==345)
b.update(edition='CB900F Hornet · 919 cc · 2006 (Spanish)', source='Honda España',url='https://motos.honda.es/wp-content/uploads/manuales/CB900F-02-0835MCZ640.pdf')
p.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
edit('src/data.js',
 ("import {matchTyres", "import {matchOil,oilCSV} from './oilData'\nimport {matchTyres"),
 ("page:1,tyres:false,coverage:''","page:1,mode:'directory',coverage:''"),
 ('if(filters.tyres && !matchTyres', "if(filters.mode==='oil' && !matchOil(b,filters.coverage))return false\n    if(filters.mode==='tyres' && !matchTyres"),
 ('if(filters.tyres){',"if(filters.mode==='tyres'){"),
 ("export const exportTyres=", "export const exportOil=rows=>downloadCSV(oilCSV(rows),'TCLOCS-engine-oil')\nexport const exportTyres="))
edit('src/main.jsx',
 ("import './tyres.css'", "import './tyres.css'\nimport './oil.css'"),
 ("directory|tyres|saved","directory|tyres|oil|saved"),
 ("tyres:{...baseFilter,tyres:true},saved:baseFilter","tyres:{...baseFilter,mode:'tyres'},oil:{...baseFilter,mode:'oil'},saved:baseFilter"),
 ("const target=!savedView&&'tyres' in values?(values.tyres?'tyres':'directory'):view","const target=savedView?'saved':values.mode||view"),
 ("{...baseFilter,tyres:filters.tyres}","{...baseFilter,mode:filters.mode}"),
 ("view==='tyres'?'Tyre specifications':", "view==='oil'?'Engine oil':view==='tyres'?'Tyre specifications':"),
 ("view={view==='tyres'?'directory':view}", "view={view==='tyres'||view==='oil'?'directory':view}"),
 ("<Details {...{bike,", "<Details mode={filters.mode} {...{bike,"))
edit('src/Directory.jsx',
 ('import {bikes,exportModels','import {bikes,exportOil,exportModels'),
 ("import {Gauge} from 'lucide-react'","import {oilOptions} from './oilData'\nimport {OilList} from './Oil'\nimport {Droplet,Gauge} from 'lucide-react'"),
 ("Find manuals, check tyre specifications or start a pre-ride inspection.","Find manuals, check tyres and engine oil, or start a pre-ride inspection."),
 ("const view=tyres=>patch({tyres,type:'',coverage:''})","""const switchMode=mode=>{if(f.mode!==mode)patch({mode,type:'',coverage:''})}
  const exportRows=f.mode==='oil'?exportOil:f.mode==='tyres'?exportTyres:exportModels
  const exportLabel=f.mode==='oil'?'Export engine oil specifications as CSV':f.mode==='tyres'?'Export tyre specifications as CSV':'Export results as CSV'"""),
 ("""        <button aria-pressed={!f.tyres} onClick={()=>f.tyres&&view(false)}><BookOpen size={16}/>Manuals</button>
        <button aria-pressed={f.tyres} onClick={()=>!f.tyres&&view(true)}><Gauge size={17}/>Tyres</button>""","""        <button aria-pressed={f.mode==='directory'} onClick={()=>switchMode('directory')}><BookOpen size={16}/>Manuals</button>
        <button aria-pressed={f.mode==='tyres'} onClick={()=>switchMode('tyres')}><Gauge size={17}/>Tyres</button>
        <button aria-pressed={f.mode==='oil'} onClick={()=>switchMode('oil')}><Droplet size={16}/>Oil</button>"""),
 ("{f.tyres?<Select icon={Gauge}", """{f.mode==='oil'?<Select icon={Droplet} label="Filter by oil grade" className="manual-select" value={f.coverage}
        shown={oilOptions[f.coverage]||'All oil grades'} onChange={coverage=>patch({coverage})}>
        <option value="">All oil grades</option>
        {Object.entries(oilOptions).map(([k,text])=><option value={k} key={k}>{text}</option>)}
      </Select>:f.mode==='tyres'?<Select icon={Gauge}"""),
 ("""title={f.tyres?'Export tyre specifications as CSV':'Export results as CSV'} aria-label={f.tyres?'Export tyre specifications as CSV':'Export results as CSV'}""","title={exportLabel} aria-label={exportLabel}"),
 ("onClick={()=>f.tyres?exportTyres(rows):exportModels(rows)}","onClick={()=>exportRows(rows)}"),
 ("{filters.tyres?<TyreList", """{filters.mode==='oil'?<OilList {...{rows,open,saved,onSave}}/>:filters.mode==='tyres'?<TyreList"""))
edit('src/Details.jsx',
 ("import {exportTyres,", "import {OilPanel} from './Oil'\nimport {exportOil,exportTyres,"),
 ("ModelContent({bike,saved,onSave,inspect})", "ModelContent({bike,saved,onSave,inspect,mode})"),
 ("    <TyrePanel bike={bike}/>","""    {mode==='oil'&&<OilPanel bike={bike}/>}
    <TyrePanel bike={bike}/>
    {mode!=='oil'&&<OilPanel bike={bike}/>}"""),
 ("Details({bike,saved,", "Details({bike,mode,saved,"),
 ("<ModelContent key={bike.id} {...{bike,saved,", "<ModelContent key={bike.id} {...{bike,mode,saved,"),
 ("its manual, tyre specifications and available library links.","its manual, tyre specifications and engine oil requirements."),
 ('        <h3>Pre-ride inspections</h3>',"""        <h3>Engine oil</h3>
        <p>Open Oil to filter by the listed SAE viscosity grades. Each entry identifies the edition used, which may differ from the general manual link. Follow its quality standard, temperature limits and restrictions.</p>
        <p>Use these specifications for the engine only. Check the handbook separately for gearbox and final drive oils. The inspection shows the same reference under Oil and other fluids.</p>
      </section>
      <section className="sources">
        <h3>Pre-ride inspections</h3>"""),
 ("Tyre data CSV</button>", """Tyre data CSV</button>
          <button className="outline" onClick={()=>exportOil(getResults(baseFilter,null))}><FileSpreadsheet size={16}/>Engine oil CSV</button>"""))
edit('src/Inspections.jsx',
 ("import {TyrePanel}", "import {OilPanel} from './Oil'\nimport {TyrePanel}"),
 ("{record.step===0&&<TyrePanel bike={recordBike(record)} inspection/>}","""{record.step===0&&<TyrePanel bike={recordBike(record)} inspection/>}
        {checklist[record.step]?.letter==='O'&&<OilPanel bike={recordBike(record)} inspection/>}"""))
edit('test.mjs',('baseFilter,tyres:true,coverage',"baseFilter,mode:'tyres',coverage"))
edit('build.mjs', ('find manuals and tyre specifications','find manuals, tyre specifications and engine oil grades'))
edit('package.json', ('Motorcycle manuals, tyre specifications and','Motorcycle manuals, tyre specifications, engine oil and'))
edit('README.md', ('available library links and tyre specifications','available library links, tyre specifications and engine oil requirements'), ('## Inspecting your motorcycle', '''## Engine oil

Choose **Oil** in the directory or open \`#oil\`. Search by make and model or use **All oil grades** to filter the listed SAE viscosity grades. The filter checks the main grade field. The manual may list additional options for specific temperatures. **Export** downloads all matching bikes, including source links, conditions and any gaps.

Check the precise variant and edition under **Applies to**. The source linked there may be a more specific handbook than the directory link. Match the quality specification and viscosity to your motorcycle and expected temperatures. Follow the manufacturer's restrictions. Where the engine and gearbox have separate oil supplies, check the handbook for the gearbox specifications.

The oil reference is also in each model’s details and under **Oil and other fluids** during an inspection. A custom bike has no assigned manual or oil specification.

## Inspecting your motorcycle'''.replace("\\\`",chr(96))))

