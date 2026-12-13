// T-CLOCS was developed by the Motorcycle Safety Foundation.
// This reference copy is published by the U.S. Army Combat Readiness Center.
export const checklistSource = 'https://safety.army.mil/Portals/0/Documents/OFF-DUTY/PMV-2/Standard/TCLOCS_checklist.pdf'

export const checklist = [
  {
    letter: 'T',
    title: 'Tyres and wheels',
    items: [
      {id: 'tyres', title: 'Tyre condition', hint: 'Check both tyres for worn tread, cuts, bulges and embedded objects. Look for uneven seating on the rim.'},
      {id: 'pressure', title: 'Tyre pressures', hint: 'Use a gauge while the tyres are cold. Compare both readings with the manual for your load.'},
      {id: 'wheels', title: 'Rims and spokes', hint: 'Look for dents or cracks in both wheels. Check for loose, bent or missing spokes where fitted.'},
      {id: 'hubs', title: 'Wheel bearings and seals', hint: 'Check for play or rough movement as the manual describes. Look for damaged seals or escaping grease.'},
      {id: 'brakes', title: 'Front and rear brakes', hint: 'With the bike upright and steady, try each brake separately. Each should hold the bike against a gentle push.'}
    ]
  },
  {
    letter: 'C',
    title: 'Controls',
    items: [
      {id: 'bars', title: 'Handlebars and grips', hint: 'Check that the bars are straight and turn freely. Make sure the grips and bar ends are secure.'},
      {id: 'levers', title: 'Levers and pedals', hint: 'Check each fitted lever and pedal for cracks, bends and loose mounts. Check for smooth movement and the free play specified in the manual.'},
      {id: 'cables', title: 'Control cables', optional: true, hint: 'Look for fraying or kinks. Turn the bars both ways and check that no cable pulls tight or snags.'},
      {id: 'hoses', title: 'Control hoses', optional: true, hint: 'Check for rubbing, splits, bulges or leaks. Make sure hoses stay clear as the bars turn.'},
      {id: 'throttle', title: 'Throttle return', hint: 'With the ignition off, operate and release the throttle with the bars straight, then fully left and right. It should return to rest every time.'}
    ]
  },
  {
    letter: 'L',
    title: 'Lights and electrics',
    items: [
      {id: 'battery', title: 'Battery', optional: true, hint: 'Check the battery mount and any accessible low-voltage terminals as the manual directs. Leave high-voltage parts untouched.'},
      {id: 'headlamp', title: 'Headlight', hint: 'Try dipped and main beam. Check that the headlight is secure and aimed as the manual describes.'},
      {id: 'rear-light', title: 'Tail and brake lights', hint: 'Check the tail light. Apply the front and rear brakes separately and confirm the brake light comes on each time.'},
      {id: 'switches', title: 'Indicators and switches', hint: 'Check all fitted indicators at the front and rear. Test the horn and other switches, including any stop switch, as the manual directs.'},
      {id: 'mirrors', title: 'Mirrors', hint: 'Check for cracks, clean the glass and make sure the mounts hold. Adjust the view from your riding position.'},
      {id: 'lenses', title: 'Lenses and reflectors', hint: 'Check that each lens and reflector is clean, intact and secure. Look for water inside the lights.'},
      {id: 'wiring', title: 'Wiring and connectors', hint: 'Look for loose plugs, exposed wires or worn insulation. Check that steering movement cannot pinch or stretch the wiring.'}
    ]
  },
  {
    letter: 'O',
    title: 'Oil and other fluids',
    items: [
      {id: 'oil', title: 'Engine oil', optional: true, hint: 'Follow the manual for bike position and engine temperature. Check the dipstick, sight glass or oil tank as fitted.'},
      {id: 'gear-oil', title: 'Gearbox and final drive oil', optional: true, hint: 'If the gearbox or final drive has a separate oil supply, check its level as the manual directs.'},
      {id: 'hydraulics', title: 'Brake and clutch fluid', optional: true, hint: 'Check the level marks on each fitted hydraulic reservoir. Investigate any low level before riding.'},
      {id: 'coolant', title: 'Coolant', optional: true, hint: 'When the bike is cold, check the expansion tank against its level marks. Never open a hot cooling system.'},
      {id: 'fuel', title: 'Fuel or charge', hint: 'Check the fuel gauge, tank or battery display for enough range to reach your next stop.'},
      {id: 'leaks', title: 'Fluid leaks', hint: 'Look under the bike and around the engine, hoses, brakes and fuel system. Resolve any leak before riding.'}
    ]
  },
  {
    letter: 'C',
    title: 'Chassis',
    items: [
      {id: 'frame', title: 'Frame and mounts', hint: 'Look for cracks or lifting paint around welds, joints and accessory mounts.'},
      {id: 'steering', title: 'Steering and swingarm', hint: 'Feel for tight spots as you turn the bars. Follow the manual to check for play in the steering head and swingarm.'},
      {id: 'suspension', title: 'Forks and rear suspension', hint: 'Check that the suspension moves smoothly and the seals are dry. Confirm the settings suit your load.'},
      {id: 'drive', title: 'Chain or belt', optional: true, hint: 'With the ignition off, check condition and tension as the manual directs. Inspect sprockets for wear. Check chain lubrication and keep belts dry.'},
      {id: 'fasteners', title: 'Fasteners', hint: 'Look for loose or missing nuts and bolts. Check that retaining clips and split pins are intact and in place.'}
    ]
  },
  {
    letter: 'S',
    title: 'Stands',
    items: [
      {id: 'side-stand', title: 'Side stand', optional: true, hint: 'Look for cracks or bends. Check that the spring holds the stand up and test any cut-out switch as the manual directs.'},
      {id: 'centre-stand', title: 'Centre stand', optional: true, hint: 'Check the legs and pivots for damage. Make sure the springs hold the stand fully retracted.'}
    ]
  }
]
