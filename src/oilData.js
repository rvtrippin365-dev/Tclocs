import {maintenanceEdition} from './data'
import oils from './oil.json'

export const oilData=(bike,year)=>maintenanceEdition(oils[bike.id],year)
