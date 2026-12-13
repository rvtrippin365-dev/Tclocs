import {CalendarDays} from 'lucide-react'
import {Select} from './ui'
import {baseFilter,getResults,modelFor,yearOptions} from './data'

export function BikeFilters({filters,patch,saved=null}){
  const {make,model,year,query}=filters
  const options=getResults({...baseFilter,query},saved)
  const makes=[...new Set(options.map(b=>b.make))]
  const byMake=make?options.filter(b=>b.make===make):options
  const models=[...new Set(byMake.map(modelFor))]
  const byModel=model?byMake.filter(b=>modelFor(b)===model):byMake
  const years=yearOptions(byModel)
  const listedYears=new Set(byModel.filter(b=>b.yearBasis==='listed').flatMap(b=>b.referenceYears))
  // Keep active filters visible even if the search no longer matches them.
  if(make&&!makes.includes(make))makes.push(make)
  if(model&&!models.includes(model))models.push(model)
  if(year&&!years.includes(year))years.push(year)

  function change(nextMake,nextModel){
    const candidates=options.filter(b=>(!nextMake||nextMake===b.make)&&(!nextModel||nextModel===modelFor(b)))
    patch({make:nextMake,model:nextModel,year:yearOptions(candidates).includes(year)?year:''})
  }
  const yearName=y=>y==='undated'?'Undated':y
  const optionName=y=>y!=='undated'&&!listedYears.has(Number(y))&&byModel.some(b=>b.referenceYears.includes(Number(y)))?y+' (handbook)':yearName(y)
  return <div className="bike-filters" role="group" aria-label="Make, model and year">
    <Select label="Filter by make" value={make} shown={make||'All makes'} onChange={value=>change(value,'')}>
      <option value="">All makes</option>
      {makes.map(m=><option key={m} value={m}>{m}</option>)}
    </Select>
    <Select label="Filter by model" value={model} shown={model||'All models'} onChange={value=>change(make,value)}>
      <option value="">All models</option>
      {make?models.map(m=><option key={m} value={m}>{m}</option>):
        makes.map(m=><optgroup key={m} label={m}>
          {[...new Set(options.filter(b=>b.make===m).map(modelFor))].map(v=><option key={v} value={v}>{v}</option>)}
        </optgroup>)}
      {!make&&model&&!options.some(b=>modelFor(b)===model)&&<option value={model}>{model}</option>}
    </Select>
    <Select icon={CalendarDays} className="year-select" label="Filter by year" value={year} shown={yearName(year)||'All years'} onChange={value=>patch({year:value})}>
      <option value="">All years</option>
      {years.map(y=><option key={y} value={y}>{optionName(y)}</option>)}
    </Select>
  </div>
}
