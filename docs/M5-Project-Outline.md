# Project Outline and M5 Progress Update

**Author:** Alexander Carvajal  
**Course:** COM-437 — Android Programming for Beginners  
**Assignment:** Android App Progress M5 — Project Activity Submission 3  
**Documentation version:** 0.2  
**Updated:** December 13, 2026

## Project purpose

Project Car Maintenance is a proposed Android app for keeping track of project car repairs, maintenance, and parts. My interest comes from working on older vehicles, where finding a discontinued part or remembering which repair was completed can take time. The app would bring those notes together so the owner can review them while working on the vehicle or shopping for parts.

The initial release will focus on a small, usable maintenance and parts log. Parts compatibility research and salvage-yard information are planned additions. A saved compatibility note will represent information entered by the user, not a guarantee that a replacement part fits.

## Current progress and limitations

The repository has been created and its original README identifies the app concept. This M5 documentation update expands that description into a project outline, identifies proposed screens and data, and adds a version changelog and verification plan.

No Android source code or runnable build is currently posted in this repository. The features below are planned work, not completed functionality. Any Android Studio code developed separately must still be added and checked before the implementation status can be updated. This documentation does not claim that emulator testing, device testing, or a Google Play release has been completed.

## Updated project outline

### 1. Vehicle information

Allow the user to add a vehicle with its year, make, model, and mileage. Use a unique record ID so maintenance entries and parts remain linked to the correct vehicle.

### 2. Maintenance and repair records

Allow the user to enter a service date, mileage, repair description, and cost. Display saved entries in a history list. Add editing and deletion after the basic save-and-display workflow works.

### 3. Parts log

Store a part name, part number, supplier, cost, and notes for each vehicle. The initial version will use manual entry rather than depend on a live supplier database. A later compatibility field could record a possible donor vehicle and the source of that information.

### 4. Screens and navigation

Plan a vehicle list, vehicle details screen, maintenance history, maintenance entry form, and parts list. Keep navigation simple so a user can choose a vehicle and reach its records with few steps.

### 5. Data storage and validation

Plan local storage so saved records remain available without internet access. Room is a candidate because it supports structured on-device data through entities, data access objects, and a database class (Android Developers, n.d.). Before implementation, confirm the library version and setup that match the Android Studio project.

Check required fields and reject negative mileage or costs. Use clear messages so a user knows why an entry was not saved. Keep one vehicle's records separate from another's.

### 6. Future features

Consider maintenance reminders, optional backup, photos of receipts or parts, and salvage-yard notes after the core log works. Optional location information would be collected only when the user requests it. Cloud backup, automatic parts searches, and continuous location tracking are outside the initial release.

## Changes made for this update

- Expanded the original one-sentence concept into an organized project outline.
- Set the initial scope to vehicle, maintenance, and parts records.
- Separated planned features from verified repository contents.
- Identified the main screens, proposed data fields, and validation needs.
- Added previous, current, and future version entries.
- Added checks and delivery tasks leading to the Module 8 submission.

## Version changelog

These versions track the documentation and intended development stages; they do not represent completed app releases.

| Version | Stage | Changes and status |
| --- | --- | --- |
| 0.1 | Previous — initial concept | Created the repository and a brief README describing an Android app for project car repairs, parts, and maintenance. |
| 0.2 | Current — M5 documentation update | Expanded the outline, clarified scope, proposed screens and data, and documented limitations, validation, and next steps. Prepared for publication to the repository and Wiki. |
| 0.3 | Planned — implementation | Add the Android Studio project; implement vehicle entry, maintenance entry, local storage, and saved-record lists. Update documentation to match features actually completed. |
| 0.4 | Planned — verification and Week 7 checkpoint | Check core workflows, correct defects, add screenshots and build instructions, and push the current source code and README to the assigned GitHub Classroom repository. |
| 1.0 | Planned — Module 8 submission | Deliver the working core app and final documentation with known limitations and evidence of completed checks. |

## Planned verification

| Check | Expected result | Current status |
| --- | --- | --- |
| Add a vehicle and reopen the app | Saved vehicle remains available. | Not yet verified |
| Save maintenance for two vehicles | Each entry appears only under its selected vehicle. | Not yet verified |
| Leave a required field blank | App explains the missing information and does not save an incomplete entry. | Not yet verified |
| Enter negative mileage or cost | App rejects the value with a clear message. | Not yet verified |
| Open saved records without internet | Locally stored records remain available. | Not yet verified |
| Build and launch the project | App builds and launches using the documented setup. | Not yet verified |

## Next steps and submission links

Publish this README and the updated outline in the repository Wiki. Confirm whether this personal repository is also the instructor-assigned GitHub Classroom destination; if a different Classroom repository is required, publish the work there as well. Add existing Android Studio source files before marking implementation tasks complete.

Before the Week 7 checkpoint, push the current code and update the README with actual setup steps, screenshots, and completed checks. Prepare the final program for Module 8. For M5, submit a downloaded copy of the published README and its direct GitHub link.

- Repository: https://github.com/Mitsu3K/Project-Car-Maintenance
- README destination: https://github.com/Mitsu3K/Project-Car-Maintenance/blob/main/README.md
- Wiki destination: https://github.com/Mitsu3K/Project-Car-Maintenance/wiki

The destinations above identify where the update should be published; this file alone does not establish that publication or course submission has occurred. GitHub supports a Wiki for longer project documentation alongside a repository README (GitHub, n.d.).

## References

Android Developers. (n.d.). *Save data in a local database using Room*. https://developer.android.com/training/data-storage/room

GitHub. (n.d.). *About wikis*. https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis
