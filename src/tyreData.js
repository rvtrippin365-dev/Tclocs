import {maintenanceEdition} from './data'
import specs from './tyres.json'

export function tyreData(bike,year){return maintenanceEdition(specs[bike.id],year)}
export const tyreSource=(b,year)=>tyreData(b,year)?.url||b.url
export const tyreScope=(b,year)=>tyreData(b,year)?.scope||b.edition||b.model
