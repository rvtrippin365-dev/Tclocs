import specs from './tyres.json'

export function tyreData(bike){return specs[bike.id]}
export const tyreSource=b=>tyreData(b).url||b.url
export const tyreScope=b=>tyreData(b).scope||b.edition||b.model
