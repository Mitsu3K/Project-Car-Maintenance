# Project Car Maintenance

An Android app built with **MIT App Inventor** for keeping vehicle maintenance and parts records on a phone.

**Author:** Alexander Carvajal  
**Course:** COM-437 — Android Programming for Beginners  
**App version:** 1.0.1  
**Updated:** December 13, 2026

## Download and open

- [Installable Android APK](releases/ProjectCarMaintenance.apk)
- [Editable MIT App Inventor project (.aia)](releases/ProjectCarMaintenance.aia)
- [Source ZIP](releases/ProjectCarMaintenance-source.zip)
- [APK download QR code](releases/APK-Download-QR.png)
- [Updated formal outline report](releases/Project-Car-Maintenance-Final-Report.docx)

To install, download the APK on an Android device, open it, and allow installation from that download source if Android asks. This is a signed classroom build, not a Google Play release.

To edit the blocks, open https://ai2.appinventor.mit.edu/ and choose **Projects > Import project (.aia) from my computer**. Select the AIA file. Open **Designer** to view the components or **Blocks** to view and edit the logic. Use **Connect > AI Companion** for live device testing. Use the Build menu to export an APK after making changes.

## Project description and problem

Owners of older cars often keep part numbers, receipts, and maintenance notes in separate places. This app keeps records associated with the vehicle they belong to. The app supports manual research notes about parts. It does not certify fitment or automatically search supplier catalogs.

## Platform and architecture

The implementation uses MIT App Inventor Designer components and actual editable Blockly blocks. It does not wrap a website in a WebViewer. One Android screen contains three panels: Garage, Add record, and History.

The front end uses arrangements, labels, buttons, text fields, a list picker, a spinner, a date picker, images, a list view, and a Canvas. The local data layer uses TinyDB. There is no cloud server, login, subscription, or background synchronization. An optional location sensor runs only while the user requests a location attachment. A timeout stops the request after approximately 20 seconds while the app remains active.

## Implemented functionality

1. **Garage:** Add a vehicle by name and select it from the vehicle picker. Blank and exact duplicate names are rejected.
2. **Records:** Save either a maintenance or parts entry with a date, whole-number mileage, description, USD cost, and optional notes.
3. **Validation:** Require a selected vehicle and description. Reject nonnumeric, negative, and fractional-mileage entries. Zero cost is allowed.
4. **History:** Show records for the selected vehicle. Tap a row to read its notes, mileage, location, and optional image.
5. **Deletion:** Request confirmation before permanently removing a selected record. Other vehicles' records are retained.
6. **Persistence:** Store vehicles, records, and the selected vehicle in TinyDB, including across app restarts.
7. **Spending:** Calculate maintenance and parts totals for the selected vehicle and draw a two-bar comparison on Canvas using a common scale.
8. **Images:** Display original car artwork and allow an optional image attachment. Copy selected attachments into private app storage.
9. **Sound:** Play an original short sound after saving when the sound checkbox is selected.
10. **Location:** Attach coordinates only after an explicit button press. Stop the location request after a fix, timeout, navigation, cancellation, or permission error.

## How to use

1. In **Garage**, enter a vehicle label such as `1991 Mitsubishi 3000GT` and tap **Add vehicle**.
2. Tap **Add record**. Choose Maintenance or Part and select the service date.
3. Enter mileage, a description or part name, and the cost in USD. Add supplier or part-number notes if useful.
4. Optionally attach a photo or current coordinates. Neither attachment is required to save a record.
5. Tap **Save record**. The app opens that vehicle's History.
6. Tap a history row for details. Use **Delete selected record** and confirm only when you want to remove it.
7. Return to Garage to view totals or choose another vehicle.

## Rubric mapping

| Required category | Actual implementation |
| --- | --- |
| Buttons | Add vehicle, navigate, save, cancel, attach location, delete, and help buttons |
| Images | Original car image and icon, record image, detail image, and ImagePicker |
| Canvas | Maintenance and parts spending bars drawn from saved data |
| Sound | SaveSound with an original synthesized WAV and a sound checkbox |
| Arrangements | Horizontal navigation and vertical Garage, Record, and History panels |
| Sensors | LocationSensor with a parameterized LocationChanged event and timeout |
| Component behaviors | Saving, filtering, drawing, attachment capture, and confirmed deletion |
| Event handlers with arguments | LocationChanged uses latitude and longitude; AfterChoosing uses choice; PermissionDenied uses permissionName; ErrorOccurred uses message |
| Variables | Vehicles, records, selected vehicle, filtered history, totals, date, and attachment state |
| Procedures with parameters | SwitchView(view) and ShowDetail(entry) |

The presence of these components establishes implementation coverage. Hardware behavior and grading still depend on device checks and the instructor's evaluation.

## Source layout

- `appinventor/src/appinventor/ai_Mitsu3K/ProjectCarMaintenance/Screen1.scm`: Designer definition.
- `appinventor/src/appinventor/ai_Mitsu3K/ProjectCarMaintenance/Screen1.bky`: editable event, procedure, and variable blocks.
- `appinventor/src/appinventor/ai_Mitsu3K/ProjectCarMaintenance/Screen1.yail`: code emitted by MIT's YAIL generator for the packaged build.
- `appinventor/assets/`: original car artwork, icon, and save sound.
- `appinventor/youngandroidproject/project.properties`: project and version settings.
- `tools/`: source generator and block validation tooling.
- `docs/`: prior outlines, wireframes, testing notes, and block-editor evidence.
- `releases/`: APK, editable AIA, source ZIP, and QR code.

## Verification

The project was loaded into MIT App Inventor's open-source Blockly editor and translated with its YAIL generator. The current source contains 53 components and 584 blocks across 43 top-level stacks. Validation found no disconnected top-level expression blocks or empty value inputs.

MIT's open-source build server compiled and signed the APK. Android's APK verifier confirmed its v1, v2, and v3 signatures. See `docs/TESTING.md` for the separate device-test results and limitations. Compilation and signature checks do not establish that every feature works on every Android device.

## Developer tooling

The AIA can be edited and rebuilt directly in MIT App Inventor without local development tools. For the optional source-generation scripts, place a checkout of `mit-cml/appinventor-sources` beside this repository as `appinventor-toolchain`, build its component metadata and Blockly testbed with Apache Ant, and install Python CairoSVG only if regenerating missing PNG assets. `build_project.py` then regenerates the Designer and Blocks source.

`compile_blocks.mjs` requires Playwright and a Chromium installation. Set `PCM_NODE_MODULES` to the directory containing Playwright when it is not installed locally, and `PCM_CHROME` to the Chromium executable when using a custom installation. The HTML harness loads only local MIT source files. The source ZIP is for review and editing; the AIA is the standard App Inventor import format.

## Privacy and limitations

- Records and private copies of images remain on this phone. No app feature uploads them to a service.
- Uninstalling the app clears its local data. There is no backup or export function in this release.
- Location requires permission and a device location provider. Saving works without it.
- Image access depends on the device's picker and storage permissions. Images copied for canceled or deleted records may remain in app storage until uninstall.
- Vehicle names are unique labels rather than a separate VIN database. Vehicle renaming and record editing are outside this version.
- Currency is USD and mileage uses whole miles. Cost summaries display two decimals.
- The APK uses a development signing certificate. Do not publish it as a production Play Store release without a managed release key and required store preparation.

## Version changelog

**1.0.1 patch:** Fixed decimal costs such as `25.00` being rejected by the base-10 digits-only check. Validation now uses the general number check. The regression test reproduces the prior failure and passes with the fix. Physical-phone save/reopen verification remains pending.


| Version | Stage | Change |
| --- | --- | --- |
| Documentation 0.1 | Previous | Repository and initial app concept |
| Documentation 0.2 | Previous M5 | Scope, proposed screens, validation plan, and changelog |
| Documentation 0.3 | Previous final outline | Formal report, original wireframes, and pitch, before implementation |
| App 1.0.0 | Current | App Inventor implementation, persistent records, spending chart, attachments, sound, location handling, and signed APK |
| App 1.1 | Future | Consider editing records, export/backup, and usability changes after device feedback |

## Reflection

The outline helped me narrow the project to information I would actually use while maintaining an older vehicle. Building the blocks required me to be specific about which record belongs to which vehicle, how invalid entries should behave, and when to stop a sensor. I also learned to distinguish a successful build from a tested feature. The next step is to use the app on a physical phone and record any differences from emulator behavior.

## References

Massachusetts Institute of Technology. (n.d.). *MIT App Inventor*. https://appinventor.mit.edu/

Massachusetts Institute of Technology. (n.d.). *Storage: TinyDB*. https://ai2.appinventor.mit.edu/reference/components/storage.html#TinyDB

Massachusetts Institute of Technology. (n.d.). *Sensors: LocationSensor*. https://ai2.appinventor.mit.edu/reference/components/sensors.html#LocationSensor

Massachusetts Institute of Technology. (n.d.). *App Inventor source code*. https://github.com/mit-cml/appinventor-sources

All included artwork and the save sound were created for this project.
