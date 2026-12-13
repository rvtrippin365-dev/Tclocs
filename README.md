# TCLOCS

[Open TCLOCS](https://rvtrippin365-dev.github.io/Tclocs/)

Search 200 motorcycle model families from 13 makes and carry out a T-CLOCS pre-ride inspection. Select **Inspect** beside a bike to start or resume its checklist. The checklist is where you can open its manual, model page and any available manual library.

## Project files

- Select **Download offline app** on the live site to save the standalone HTML file.
- [Motorcycles and manuals](assets/data.json), [tyre data](src/tyres.json) and [engine oil data](src/oil.json) share stable motorcycle IDs.
- [Python tools](python/) include a current data reader and an archive of the research, preparation and verification scripts.
- [App source](src/) contains the React components and inspection checklist.

The app stores saved motorcycles and inspection history in the rider’s browser. Those records stay on the device.

## Using the app

Open `site/index.html` in a modern browser. The directory and inspections work offline. External manuals and other web links need an internet connection.

- Type a make or model into the search bar. Press `/` to focus the search.
- Select a row to see tyre specifications and engine oil requirements. Check the motorcycle’s year, market, engine and trim against the manual.
- Use the Make, Model and Year filters together in the directory, Saved and the inspection picker. Years marked “handbook” date the reference. They may differ from a motorcycle’s model year. Click a column header to sort on desktop or use the sort button on mobile.
- Use Export to download a CSV of all matching models. Page references are included in tyre and oil exports. Open the inspection checklist to follow the manual links.
- Bookmark a motorcycle to find it under Saved. Bookmarks and display preferences stay in the current browser.
- Open About TCLOCS for downloads.

## Find a bike by VIN

1. Choose **Scan VIN** in the directory, on an empty checklist or in the motorcycle picker. The live site needs camera permission for scanning. You can also upload a photo or type the 17 characters.
2. Centre the VIN barcode in the camera frame and hold it still. For a printed VIN, fill the frame with a single line and tap **Read text**. Check the result against the bike and correct any misread characters.
3. Choose **Find bike**. Confirm the model, year, trim and market before selecting a result. A possible match may point to a different handbook year or a related model. If none fits, use the directory search or choose a custom name in the inspection picker.
4. Optionally tick **Remember this VIN on this device** before selecting the bike. Look up the same VIN again to use or forget the saved link. Inspection history remains tied to the selected catalogue entry.

The app reads Code 39, Code 128 and QR codes on the device. Printed text recognition loads Tesseract software and language data from jsDelivr on demand, with file integrity checks. No image is uploaded. Use the HTTPS site or localhost for camera access.

For new VINs, **Find bike** sends characters 1–8 and 10–11 to the [NHTSA vPIC decoder](https://vpic.nhtsa.dot.gov/decoder/). The check digit and last six serial digits are omitted. Partial VINs can return an uncertain model year. The decoder primarily covers US-market vehicles. Other markets may require manual selection. Saved links use a SHA-256 fingerprint and bike ID in this browser. Full VINs are excluded from app storage, inspection history and exports.

Barcode reading, typed entry and remembered links can work offline. New automatic lookups and initial text reader downloads need internet access.

## Tyre reference

Choose **Tyres** in the directory or open `#tyres`. Each entry identifies the model or manual edition, with separate front and rear columns. Select **All tyre data** to filter for pressures, numeric tread figures or missing values. **Export** includes all matching motorcycles across pages, with a separate row for each load, pressure or wear condition. The same reference appears in the model details and in the first inspection section for a directory bike. No specification is assigned to custom names.

Use the stated year, market, variant, tyre sizes and load to determine whether the figures apply to your bike. Some directory entries represent multiple model years. The tyre section of the inspection checklist links to the handbook used for the figures. Its edition can differ from the one listed in the directory.

Check pressures cold and compare the correct handbook with the label on the motorcycle. Preserve the manufacturer’s units and rounding. Observe speed and load limits. A tread figure can be a replacement threshold, a service limit, a standard depth or a legal limit quoted in an older manual. Follow the current local law if it is stricter. When values are missing, conflict or do not clearly apply to your model, check with your dealer before riding. A dash or blank value means unverified.

## Engine oil

Choose **Oil** in the directory or open `#oil`. Search by make and model or use **All oil grades** to filter the listed SAE viscosity grades. The filter checks the main grade field. The manual may list additional options for specific temperatures. **Export** downloads all matching bikes, including page references, conditions and any gaps.

Check the precise variant and edition under **Applies to**. Check the handbook linked in the checklist’s oil section for the exact specification. Match the quality specification and viscosity to your motorcycle and expected temperatures. Follow the manufacturer's restrictions. Where the engine and gearbox have separate oil supplies, check the handbook for the gearbox specifications.

The oil reference is also in each model’s details and under **Oil and other fluids** during an inspection. A custom bike has no assigned manual or oil specification.

## Inspecting your motorcycle

1. Select **Inspections** and choose your motorcycle or enter a custom name. You can also open a directory entry and select **Inspect this motorcycle** to start or resume a draft for that model. The odometer reading is optional. Manual links appear for a selected directory bike. Custom bikes have no assigned manual.
2. Work through tyres and wheels, controls, lights and electrics, oil and other fluids, chassis, and stands. Mark each check **Pass** or **Issue**. Use **N/A** only where a part is not fitted. Select the same result again to clear it. Add notes for readings and faults.
3. Choose **Review inspection** to find missed checks or revisit a section. Once each check has a result, choose **Finish inspection** to save a read-only report. Start a new inspection for each ride.
4. Use **History** to resume drafts and review completed inspections. Records stay in that browser for that copy of TCLOCS. Clearing browser data can erase them. Export a CSV to keep a separate copy. The downloaded app does not include your records.

The 30 checks follow the Motorcycle Safety Foundation’s [T-CLOCS checklist](https://safety.army.mil/Portals/0/Documents/OFF-DUTY/PMV-2/Standard/TCLOCS_checklist.pdf), hosted by the U.S. Army Combat Readiness Center. Follow the correct manual for your motorcycle’s year, market and trim. A completed report does not certify that the bike is safe to ride. Resolve any issues and recheck the motorcycle before riding.

## Development

GitHub Pages serves the root of `main`. After changing the app, run `npm run build` and commit both `index.html` and `site/index.html` to update the main address and existing bookmarks. On GitHub Pages, **App source** downloads the full repository ZIP including the Python scripts.

Use Node.js 22 or newer and npm. In the directory containing `package.json`, run the following commands.

```sh
npm ci
npm test
npm run build
npm start
```

The local server listens on port 3000 unless you set the PORT environment variable. It serves the app and its downloads without built-in authentication. Apply access controls if you host the app.

The build creates a self-contained HTML file and a ZIP containing source files and the built app. The app uses `assets/data.json` for the directory. Keep existing IDs stable. Never reuse an ID from a removed model. Gaps are intentional so bookmarks, model links and inspection reports continue to refer to the same motorcycles. History retains reports for deleted models under their old IDs. Keep item IDs stable in `src/checklist.js` to preserve the association between checks and prior answers.

Manufacturer marks identify makes. Their source URLs are in `assets/logos-sources.json`. The hero image was generated for TCLOCS. See THIRD-PARTY-NOTICES.txt for software and font licences.

The tyre references are in `src/tyres.json`, keyed by the same stable motorcycle IDs as the directory. Each row of `p` (pressure) or `t` (tread) lists the condition, front value and rear value in source units. Always update the source URL, page reference and edition when changing a specification. Keep the manual files outside the app bundle.
