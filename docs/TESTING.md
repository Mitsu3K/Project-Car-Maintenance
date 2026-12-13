# Verification record

Date: December 13, 2026  
App: Project Car Maintenance 1.0.1

## Completed checks

| Check | Result | What it establishes |
| --- | --- | --- |
| Load Designer and Blocks using MIT's open-source Blockly editor | PASS | 53 components, 584 blocks, and 43 top-level stacks loaded |
| Generate YAIL using MIT's generator | PASS | No disconnected top-level expression blocks or empty required value inputs |
| Compile APK with MIT's open-source build server | PASS | Designer, YAIL, component code, and Android resources compile |
| Verify APK signing | PASS | Android APK verifier validates v1, v2, and v3 signatures |
| Install and launch Android APK | PASS, initial build | APK installed and Screen1 opened on Android 6 / API 23 software emulator |
| Capture Android UI | PASS, initial build | `app-garage-empty.png` is an actual Android screenshot |
| Block-logic simulation | PASS, 15 tests | Tests actual BKY event flows with simulated components, as listed below |

The initial emulator screenshot revealed centered Canvas labels at the left edge. The final source explicitly sets left alignment, then passed block generation, compilation, and signature verification again. The final alignment change has not received another emulator render.

## Logic simulation coverage

Run `python3 tools/test_blocks.py` from the repository root. The test harness reads the actual Screen1.bky file. It simulates component calls and TinyDB storage; it does not run Android or prove hardware behavior.

1. Empty startup and a zero-total chart.
2. Blank and duplicate vehicle validation.
3. Save without a selected vehicle.
4. Valid maintenance record, total, and sound call.
5. Blank description, nonnumeric cost/mileage, negative values, and fractional mileage rejection.
6. Zero-cost records and parts totals.
7. Filtering two vehicles' histories.
8. Simulated restart with saved storage.
9. Canceling and confirming deletion while retaining another vehicle's record.
10. LocationChanged event arguments and sensor stop.
11. Location timeout and permission denial.
12. Stopping location capture on navigation.
13. Disabling the save sound.
14. Copying an image attachment to a private-path result.

## Physical phone checks still required

These have not been marked passed. The emulator environment disconnected before the end-to-end record-entry checks could be completed.

- Add two vehicles and save both maintenance and parts records.
- Force-close and reopen the app, then verify both vehicles and their records.
- Test invalid inputs through the actual keyboard and verify messages.
- Select and delete one record, confirming that the other vehicle's history remains.
- Check the Canvas labels and spending bars after changing vehicles.
- Listen to the save sound and test the checkbox.
- Pick a photo, reopen its record, restart the app, and verify the private image copy still opens.
- Grant and deny location permission. Try a GPS fix and a timeout. Verify saving without location works.
- Review the layout on a current Android phone and test its storage permissions.

## Scope limits

No physical GPS fix, photo-provider interaction, or audible playback has been verified. No Google Play release, background sync, or cloud service is included. There is no backup/export feature or record editing in 1.0.0. Completion of these build and logic checks does not establish a 100% functionality grade.

## 1.0.1 decimal validation regression

A user phone screenshot confirmed installation and launch, then showed valid mileage `30000` and cost `25.00` rejected in 1.0.0. MIT runtime `is-base10?` accepts only digits, while `is-number?` accepts decimal numeric text. The Blocks OP changed from BASE10 to NUMBER. The simulator now distinguishes those operations; reproducing BASE10 rejects the reported entry, and NUMBER saves it with a $25 total. Fifteen logic tests pass. The rebuilt APK still requires a physical-phone save/reopen retest. Install this update over the existing app; it uses the same package, signing key, and TinyDB namespace.
