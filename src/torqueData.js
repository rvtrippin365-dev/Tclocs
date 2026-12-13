import {maintenanceEdition} from './data'
import torques from './torque.json'

export function torqueData(bike,year){
  return maintenanceEdition(torques[bike?.id],year)
}

export const needsMaintenanceYear=bike=>!!torques[bike?.id]?.editions

// Reader page numbers are different from printed page numbers in some manuals.
export function torqueSource(data,row){
  const url=new URL(row.url||data.url)
  const page=/^(PDF|ManualsLib) p\. (\d+)$/.exec(row.ref)
  if(page?.[1]==='PDF')url.hash='page='+page[2]
  if(page?.[1]==='ManualsLib'){
    url.searchParams.set('page',page[2])
    url.hash='manual'
  }
  return url.href
}
