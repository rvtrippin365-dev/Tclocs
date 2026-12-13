const silver = '#c0c7ce'
const steel = '#828b98'
const dim = '#59626e'
const coal = '#191b20'
const gunmetal = '#2c3038'
const hot = '#ff6928'
const ember = '#6c341f'

function Wheel({front, lit}) {
  const line = lit ? hot : silver
  const mid = lit ? '#ce5723' : steel
  const hubSize = front ? 43 : 30
  return <g transform={front ? 'translate(475 211)' : 'translate(85 211)'} stroke={line}>
    <circle r="81" strokeWidth={lit ? 5 : 3} fill={lit ? '#3d261e' : coal}/>
    <circle r="75" stroke={mid} strokeWidth="1.6"/>
    {Array.from({length:32},(_,i)=><path key={i} d="M-6 -80l5 4" transform={'rotate('+i*11.25+')'} stroke={mid} strokeWidth="1.7"/>)}
    <circle r="62" fill={coal} strokeWidth="3"/>
    <circle r="57" stroke={mid} strokeWidth="1.7"/>
    {Array.from({length:5},(_,i)=><g key={i} transform={'rotate('+i*72+')'}>
      <path d="M-4-7Q-3-33-18-54L-11-56Q-3-39 3-39Q10-40 11-56L18-54Q8-33 5-7Z" fill={gunmetal} stroke={mid} strokeWidth="1.9"/>
    </g>)}
    <circle r={hubSize} stroke={mid} strokeWidth={front?9:7}/>
    <circle r={hubSize} stroke={coal} strokeDasharray={front?'2 8':'1 6'} strokeWidth="3.5"/>
    <circle r={hubSize-6} stroke={steel} strokeWidth="1.5"/>
    {Array.from({length:6},(_,i)=><g key={i} transform={'rotate('+i*60+')'}>
      <path d={front?'M-10-10L-16-33L-5-37L4-11Z':'M-9-8L-12-21L-3-24L3-9Z'} fill={gunmetal} stroke={steel} strokeWidth="1.7"/>
      <circle cy={front?-31:-19} r="2.2" fill={silver} stroke="none"/>
    </g>)}
    <circle r="13" fill={gunmetal} strokeWidth="2"/>
    <circle r="7" strokeWidth="2"/>
  </g>
}

// The drawing uses a common axle line and wheel scale for all six inspection areas.
export function BikeDiagram({section}) {
  const colour = (n,base=silver) => section===n ? hot : base
  const body = (n,base=gunmetal) => section===n ? ember : base
  const chassis = colour(4)
  const controls = colour(1)
  const lights = colour(2)
  const fluids = colour(3)
  return <svg viewBox="0 0 560 296" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"
    style={{display:'block',width:'100%',height:'auto'}} fill="none" stroke={silver} strokeWidth="2.6" strokeLinejoin="round" strokeLinecap="round">
    <Wheel lit={section===0}/>
    <Wheel front lit={section===0}/>

    {/* Rear guard, subframe and suspension */}
    <path d="M51 54L26 75L15 96M62 54L43 79L24 85" stroke={steel} strokeWidth="4"/>
    <path d="M6 84L23 95L18 105L2 93Z" fill={gunmetal}/>
    <path d="M75 123Q146 102 176 166L158 171Q132 124 75 123Z" fill={gunmetal} stroke={steel}/>
    <g stroke={chassis}>
      <path d="M82 64L169 103L229 161L209 119L146 78M116 79L143 120L176 102" strokeWidth="6"/>
      <path d="M151 175L202 92" strokeWidth="7"/>
      {Array.from({length:8},(_,i)=><path key={i} d="M183 96l21 8" transform={'translate('+(-4*i)+' '+(6.5*i)+')'} strokeWidth="3.8"/>)}
      <path d="M81 203L146 172L211 162L234 193L195 207L88 221L75 216Z" fill={body(4)}/>
      <path d="M92 203L191 185L176 197L103 211M132 190L154 180L186 175" strokeWidth="2" stroke={colour(4,steel)}/>
      <path d="M54 211A31 31 0 0 1 83 180L223 170A19 19 0 0 1 228 208L91 242A31 31 0 0 1 54 211Z" stroke={colour(4,steel)} strokeWidth="4.5" strokeDasharray="2 5.5"/>
    </g>
    <circle cx="85" cy="211" r="7" fill={coal}/>
    <path d="M121 153L144 172L132 179L111 162Z" stroke={colour(0)} fill={body(0)}/>

    {/* Engine block, pipes and underbody silencer */}
    <path d="M235 121L312 112L351 141L339 211L318 239L237 236L204 199Z" fill={coal} stroke={steel}/>
    {[0,13,26].map(offset=><g key={offset} transform={'translate('+(-offset)+' 0)'}>
      <path d="M348 147Q389 160 368 206L355 233Q350 246 324 246H285" stroke={steel} strokeWidth="12"/>
      <path d="M351 148Q390 159 366 205L352 232Q347 243 325 243H286" stroke={coal} strokeWidth="6.5"/>
    </g>)}
    <path d="M325 230L339 243L312 255L258 254L158 231L153 215L177 213L246 226Z" fill={gunmetal} stroke={steel}/>
    <path d="M166 219L260 241L310 244M171 225L260 247" stroke={dim}/>
    <path d="M279 220L308 221L299 249L279 246Z" fill={gunmetal} stroke={steel}/>
    <g transform="rotate(16 316 144)">
      <path d="M278 116H343V176L331 195L281 175Z" fill={coal} stroke={steel}/>
      {Array.from({length:6},(_,i)=><path key={i} transform={'translate(0 '+i*8+')'} d="M283 122H342" stroke={steel} strokeWidth="2"/>)}
      <path d="M300 122L306 171M329 120V173" stroke={dim} strokeWidth="5"/>
    </g>
    <path d="M244 139H283L306 166L318 195L310 223L255 222L219 204Z" fill={gunmetal}/>
    <circle cx="295" cy="199" r="22" stroke={steel} fill={coal}/>
    <g stroke={fluids}>
      <circle cx="268" cy="190" r="35" fill={body(3)}/>
      <circle cx="268" cy="190" r="26" strokeWidth={section===3?5:2}/>
      <path d="M250 192A19 19 0 0 1 271 172M276 206Q287 200 286 187" stroke={colour(3,steel)}/>
      <circle cx="308" cy="207" r="5.5" fill={body(3)}/>
      <path d="M337 169Q365 167 373 143M365 103L389 101L377 156L358 151Z" fill={body(3)} strokeWidth="3.3"/>
      <path d="M369 112L381 110M367 121L379 119M365 130L377 128M363 139L375 137" stroke={colour(3,steel)}/>
    </g>
    {Array.from({length:8},(_,i)=><circle key={i} cx="268" cy="159" r="1.8" transform={'rotate('+45*i+' 268 190)'} fill={silver} stroke="none"/>)}

    {/* Trellis frame and battery housing */}
    <g stroke={chassis}>
      <path d="M186 96L221 174L250 126L313 121L372 79M210 102L247 125L218 129M244 159L219 144L193 176L201 198L231 196Z" fill={body(4)} strokeWidth="5"/>
      <path d="M217 105L287 145L341 103M209 123L231 184" strokeWidth="5"/>
      <circle cx="218" cy="180" r="11" fill={coal}/>
      <circle cx="218" cy="180" r="4" strokeWidth="2"/>
    </g>
    <path d="M156 84L202 90L211 117L177 110Z" stroke={lights} fill={body(2)}/>
    <path d="M174 97L189 100" stroke={lights} strokeWidth="4"/>
    <path d="M158 90L117 121L109 118" stroke={steel} strokeWidth="4"/>
    <path d="M49 41Q94 29 132 46L169 58Q195 65 241 56L253 78L200 89L134 69L62 59Z" fill={coal}/>
    <path d="M39 34L87 43L153 63L210 81L179 95L98 71L42 50Z" fill={gunmetal}/>
    <path d="M47 41L112 59L149 76L81 58Z" stroke={steel} fill={coal}/>
    <path d="M39 39L68 51L65 61L42 53Z" stroke={lights} fill={colour(2,steel)}/>
    <path d="M116 48Q155 69 215 70" stroke={steel} strokeWidth="2"/>

    {/* Sculpted tank and radiator cowl */}
    <path d="M216 67Q230 35 269 30Q309 24 338 41L368 61L350 101L277 113L250 100Z" fill={gunmetal} strokeWidth="3.5"/>
    <path d="M229 60Q253 23 324 41L344 53L298 48L264 56L251 71Z" stroke={steel} strokeWidth="2"/>
    <path d="M223 66L255 70L292 59L339 61L269 83L248 80Z" fill={steel} stroke="none"/>
    <path d="M272 31L278 26L304 25L311 30" strokeWidth="3"/>
    <path d="M203 75L252 81L286 109L239 105Z" fill={coal}/>
    <path d="M272 88L365 65L376 78L341 129L292 140L319 106Z" fill={gunmetal}/>
    <path d="M287 88L360 73L346 87L319 97ZM356 89L337 120L309 128L331 104Z" stroke={steel} strokeWidth="2" fill={coal}/>
    <path d="M344 98L331 116" stroke={steel}/>
    <circle cx="279" cy="64" r="4" fill={coal} stroke={steel}/>

    {/* Front forks, mudguard, brake and axle */}
    <path d="M387 63L462 207" stroke={steel} strokeWidth="9"/>
    <path d="M379 164Q439 88 539 143L467 135L431 148L426 164Z" fill={gunmetal}/>
    <path d="M399 151Q438 117 502 132" stroke={steel} strokeWidth="2"/>
    <g stroke={chassis}>
      <path d="M372 44L409 117L429 111L392 36Z" fill={body(4)}/>
      <path d="M380 49L412 108M421 116L472 212" strokeWidth="5"/>
      <path d="M427 132L445 127L488 215L467 221Z" fill={body(4)}/>
      <path d="M439 140L472 209" stroke={colour(4,steel)} strokeWidth="4"/>
      <path d="M391 93L416 83M404 113L428 102" strokeWidth="5"/>
    </g>
    <circle cx="475" cy="211" r="8" fill={coal}/>
    <path d="M411 191L423 174L443 175L450 189L434 210L415 207Z" stroke={colour(0)} fill={body(0)}/>
    <path d="M421 202L440 181M423 188L430 180" stroke={colour(0,steel)}/>
    <path d="M395 39Q422 104 430 175" stroke={dim} strokeWidth="2"/>

    {/* Headlamp, indicators and handlebar controls */}
    <path d="M393 51L411 39L431 49L429 66L411 82Z" fill={gunmetal}/>
    <path d="M426 46Q448 52 445 82L433 100L412 91L408 65Z" stroke={lights} fill={body(2)}/>
    <path d="M429 52Q446 66 439 84L432 92L420 88L418 65Z" stroke={lights} fill={colour(2,steel)}/>
    <path d="M418 71L444 75" stroke={coal} strokeWidth="4"/>
    <path d="M395 60L412 62L410 69L397 69Z" stroke={lights} fill={body(2)}/>
    <path d="M375 40L399 26L408 39L393 48Z" stroke={steel} fill={coal}/>
    <g stroke={controls}>
      <path d="M382 45L363 26L333 26" strokeWidth="6"/>
      <path d="M363 23L350 10L332 9" strokeWidth="3"/>
      <path d="M308 3L337 4L342 14L321 17L308 11Z" fill={body(1)}/>
      <path d="M333 21H356V31H333Z" fill={body(1)}/>
      <path d="M358 23L374 18L390 23M357 30L340 36L324 34" strokeWidth="3.5"/>
      <path d="M199 173L180 203L193 210L221 194Z" fill={body(1)}/>
      <path d="M189 205L231 214L243 213" strokeWidth="4"/>
      <rect x="168" y="201" width="27" height="8" rx="3" fill={body(1)}/>
    </g>
    <g stroke={colour(5)} fill={body(5)}>
      <path d="M222 218L235 219L197 287L197 291H166L168 286L189 283Z" strokeWidth={section===5?4:2.5}/>
      <path d="M217 226L189 268" strokeWidth="4" strokeDasharray="1 4"/>
      <circle cx="228" cy="220" r="6"/>
    </g>
  </svg>
}
