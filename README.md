# TCLOCS

[Open TCLOCS](https://rvtrippin365-dev.github.io/Tclocs/)

Search 187 motorcycle model families from 13 makes and carry out a T-CLOCS pre-ride inspection. Select **Inspect** beside a bike to start or resume its checklist. The checklist is where you can open its manual, model page and any available manual library.

## Project files

- [Motorcycles and manuals](assets/data.json), [tyre data](src/tyres.json), [engine oil data](src/oil.json) and [tightening torques](src/torque.json) share stable motorcycle IDs.
- [Python tools](python/) include a current data reader and an archive of the research, preparation and verification scripts.
- The `src/` directory contains the React components and inspection checklist.

The app stores display preferences and inspection records in the rider’s browser. Those records stay on the device.

## Using the app

Open `site/index.html` in a modern browser. The directory and inspections work offline. External manuals and other web links need an internet connection.

- Type a make or model into the search bar. Press `/` to focus the search.
- Select a row to see tyre specifications, engine oil requirements and tightening torques. Check the motorcycle’s year, market, engine and trim against the manual.
- Use the Make, Model and Year filters together in the directory and the inspection picker. Years marked “handbook” date the reference. They may differ from a motorcycle’s model year. Click a column header to sort on desktop or use the sort button on mobile.
- Open the inspection checklist to follow the manual links.

## Tyre reference

Select a motorcycle to see its tyre specifications, including separate front and rear values. The same information appears in the first inspection section. Custom bikes have no assigned specifications.

Use the stated year, market, variant, tyre sizes and load to determine whether the figures apply to your bike. Some directory entries represent multiple model years. The tyre section of the inspection checklist links to the handbook used for the figures. Its edition can differ from the one listed in the directory.

Check pressures cold and compare the correct handbook with the label on the motorcycle. Preserve the manufacturer’s units and rounding. Observe speed and load limits. A tread figure can be a replacement threshold, a service limit, a standard depth or a legal limit quoted in an older manual. Follow the current local law if it is stricter. When values are missing, conflict or do not clearly apply to your model, check with your dealer before riding. A dash or blank value means unverified.

## Engine oil

Select a motorcycle to see its recommended engine oil grade and quality specification. The manual may list additional options for specific temperatures.

Check the precise variant and edition under **Applies to**. Check the handbook linked in the checklist’s oil section for the exact specification. Match the quality specification and viscosity to your motorcycle and expected temperatures. Follow the manufacturer's restrictions. Where the engine and gearbox have separate oil supplies, check the handbook for the gearbox specifications.

The oil reference also appears under **Oil and other fluids** during an inspection. A custom bike has no assigned manual or oil specification.

## Tightening torques

Open **Tightening torques** in a motorcycle’s details or in any inspection section. Each entry gives the fastener, its tightening torque in newton-metres (N·m) and a page or section reference. The references open the manual or service instructions from the inspection checklist.

Check **Applies to** against the bike’s model year, variant and equipment. If several editions are available, select the matching year. An unlisted year has no verified figures. The directory includes bikes with at least one verified routine maintenance torque. Fastener coverage varies by model. Figures for optional kits, special setup and recalls alone do not qualify a bike for inclusion.

Read the full procedure before working on a fastener. Follow the specified thread preparation, replacement requirements, tightening stages and sequence. If a figure is missing or the fit is uncertain, check the correct service manual or ask a qualified technician.

## Inspecting your motorcycle

1. Select **Inspections** and choose your motorcycle or enter a custom name. You can also open a directory entry and select **Inspect this motorcycle** to start or resume a draft for that model. Manual links appear for a selected directory bike. Custom bikes have no assigned manual.
2. Work through tyres and wheels, controls, lights and electrics, oil and other fluids, chassis, and stands. Mark each check **Pass** or **Issue**. Use **N/A** only where a part is not fitted. Select the same result again to clear it. Add notes for readings and faults.
3. Choose **Review inspection** to find missed checks or revisit a section. Once each check has a result, choose **Finish inspection** to save a read-only report. Start a new inspection for each ride.
4. Your current checklist reopens in this browser. The app keeps records on this device but does not list past reports.

The 30 checks follow the Motorcycle Safety Foundation’s [T-CLOCS checklist](https://safety.army.mil/Portals/0/Documents/OFF-DUTY/PMV-2/Standard/TCLOCS_checklist.pdf), hosted by the U.S. Army Combat Readiness Center. Follow the correct manual for your motorcycle’s year, market and trim. A completed report does not certify that the bike is safe to ride. Resolve any issues and recheck the motorcycle before riding.

## Development

GitHub Pages serves the root of `main`. After changing the app, run `npm run build` and commit both `index.html` and `site/index.html` to update the main address and existing bookmarks.

Use Node.js 22 or newer and npm. In the directory containing `package.json`, run the following commands.

```sh
npm ci
npm test
npm run build
npm start
```

The local server listens on port 3000 unless you set the PORT environment variable. It serves the app and its downloads without built-in authentication. Apply access controls if you host the app.

The build creates a self-contained HTML file and a ZIP containing source files and the built app. The app uses `assets/data.json` for the directory. Keep existing IDs stable. Never reuse an ID from a removed model. Gaps are intentional so model links and inspection reports continue to refer to the same motorcycles. Keep item IDs stable in `src/checklist.js` to preserve the association between checks and prior answers.

Manufacturer marks identify makes. Their source URLs are in `assets/logos-sources.json`. The hero image was generated for TCLOCS. See THIRD-PARTY-NOTICES.txt for software and font licences.

The tyre references are in `src/tyres.json`, keyed by the same stable motorcycle IDs as the directory. Each row of `p` (pressure) or `t` (tread) lists the condition, front value and rear value in source units. Always update the source URL, page reference and edition when changing a specification. Keep the manual files outside the app bundle.
