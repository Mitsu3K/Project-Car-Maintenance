# Project Car Maintenance: Final Project Outline

Alexander Carvajal
COM-437 — Android Programming for Beginners
December 13, 2026
Documentation version 0.4

Status: App built and APK compiled. Physical-device verification remains.

## I. Project description

## A. Purpose

Project Car Maintenance is an Android app that would help owners of older vehicles organize repairs, maintenance history, and parts information. I chose this project because working on older cars often involves keeping track of discontinued parts and remembering what work has already been completed.

## B. Intended users and scope

The initial audience is individual owners who maintain or restore their own vehicles. Version 1.0 provides a local vehicle, maintenance, and parts log. Supplier searches, cloud backup, and automated compatibility matching would remain future work.

## C. Current status

The project now includes an MIT App Inventor implementation, editable Designer and Blocks files, an AIA project, and a signed classroom APK. The blocks passed MIT editor and YAIL-generation checks. Fourteen logic-simulation tests passed, and an initial build installed and launched on an Android 6 emulator. Physical-device checks remain open. Compilation and launch do not prove that every feature works on every phone.

## II. Problem addressed

## A. Scattered repair information

A vehicle owner may keep receipts, part numbers, and repair notes in different places. This makes it difficult to review service history or find a supplier while working on a car. The proposed app would link these records to the correct vehicle.

## B. Example use

Before visiting a salvage yard, an owner could open a saved parts entry and review its part number, supplier notes, and possible donor vehicle. Compatibility information would remain a user-entered research note. The owner would still need to verify fitment before purchasing or installing a part.

## C. Success criteria

The app includes save, retrieval, vehicle filtering, and confirmed deletion. Logic-simulation tests cover persistence and isolation between vehicles. Saving and reopening records still require an end-to-end check on a physical Android phone.

## III. Platform

## A. Target environment

The app targets Android using MIT App Inventor. Its interface supports touch entry and uses TinyDB for local saved records. An initial APK installed and launched on an Android 6 / API 23 emulator. Broader compatibility requires testing on a current Android phone.

## B. Development tool decision

The M5 outline considered Android Studio. I selected MIT App Inventor for implementation because the supplied course activities and final rubric refer to its Designer, Blocks Editor, Canvas, arrangements, sound, and sensors. The delivered AIA contains actual editable blocks rather than a website wrapper.

## IV. Front-end and back-end support

## A. Front end

The interface would include a vehicle list, vehicle details, maintenance history, an entry form, and a parts list. Clearly labeled buttons would open a selected vehicle, add an entry, save changes, or cancel. Forms would display specific messages for missing or invalid values.

## B. Local data and application logic

Each vehicle uses a unique user-entered label. Records store that label and an entry ID. TinyDB stores vehicles, records, and the selected vehicle locally, without a cloud server or account. TinyDB provides persistent on-device storage in App Inventor (Massachusetts Institute of Technology, n.d.-b). Renaming vehicles and cloud synchronization are outside version 1.0.

## C. Future services and privacy

Optional backup could become a later feature after a storage service and access controls are designed. A salvage-yard location feature would request location only when the user chooses to capture it. The initial design does not require continuous location tracking or uploading personal records.

## V. Functionality

## A. Vehicle records

Allow entry of year, make, model, and mileage. Validate required fields and prevent negative mileage. Use the selected vehicle ID when loading its related records.

## B. Maintenance and parts

Allow maintenance dates, mileage, descriptions, and costs. Allow part names, part numbers, supplier information, costs, and notes. Add editing and deletion after the basic save-and-display workflow works. Reject invalid costs and explain why an entry cannot be saved.

## C. Events, arguments, and variables

A save action would read the entered values, pass the selected vehicle ID and record values to a validation routine, and save only valid entries. Variables would include the selected vehicle ID and current form values. The source includes actual event blocks, global variables, SwitchView(view), and ShowDetail(entry). LocationChanged consumes latitude and longitude, and the confirmation event consumes the user’s choice.

## D. Optional component behaviors

The app includes an original car image, a photo picker with private file copies, a two-bar Canvas spending graphic, and an optional original save sound. Location capture starts on request and stops after a fix, timeout, navigation, or permission error. The components and logic are implemented, but photo-provider behavior, audible playback, and a physical GPS fix remain unverified.

## VI. Design and wireframes

## A. Screen sequence

The wireframes show a user selecting a vehicle, opening its details, and entering a maintenance record. A successful save would return the user to the relevant history. Cancel would leave the stored data unchanged.

## B. Visual approach

Use readable labels, consistent spacing, and controls grouped by task. Display costs and mileage with clear units. Provide text confirmation so a sound is never the only way to know whether a save succeeded.

## C. Wireframe status

Figure 1 contains original design illustrations with sample data. The screens represent the intended interface and do not show an implemented application.

Figure 1. Original wireframes with sample data, not working app screenshots.

![Original app wireframes](https://raw.githubusercontent.com/Mitsu3K/Project-Car-Maintenance/main/docs/wireframes.svg)

## VII. Version changelog and progress

## A. Previous documentation, version 0.1

The initial repository established the project name and a short description of the car maintenance concept.

## B. M5 documentation, version 0.2

The M5 update expanded the scope into vehicle, maintenance, and parts records. It added proposed screens, local-storage considerations, validation requirements, and a changelog. It identified all app features as planned.

## C. Previous documentation, version 0.3

This final-assignment outline adds a formal structure, the problem statement, platform decision, front-end and back-end support, original wireframes, and a reflection. It also identifies the rubric requirements that remain incomplete. Version 0.3 describes documentation progress, not a software release.

## D. Current app, version 1.0.0

Version 1.0.0 implements vehicle and record entry, validation, filtered history, spending totals, confirmed deletion, local persistence, and optional attachments. The APK compiles and its signatures verify. Future work includes physical-device verification, record editing, backup/export, and usability improvements based on feedback.

## VIII. Verification and portfolio publication

## A. Verification plan

Completed checks include block loading, YAIL generation, APK compilation, and APK signature verification. Fourteen tests execute the actual block structure with simulated components. An initial Android emulator build installed and launched. The final source corrects the Canvas text alignment observed in that smoke test. A final end-to-end save-and-reopen test, photo attachment, audible sound, and GPS fix still require a physical device. See docs/TESTING.md for the evidence and remaining checklist.

## B. Repository and Wiki

Document the outline in the GitHub README and publish the outline in the repository Wiki. GitHub distinguishes the README overview from longer Wiki documentation (GitHub, n.d.). Preserve the M5 outline as a prior documentation stage and confirm that the repository meets the GitHub Classroom requirement.

## C. Final portfolio files

The package includes the app name and reflection, editable AIA, signed APK, source ZIP, and a QR code pointing to the repository APK download. The actual Wiki publication, Classroom repository confirmation, physical-device checks, and course submission remain outstanding.

## D. Links

Repository: https://github.com/Mitsu3K/Project-Car-Maintenance
README: https://github.com/Mitsu3K/Project-Car-Maintenance/blob/main/README.md
Wiki destination: https://github.com/Mitsu3K/Project-Car-Maintenance/wiki
Pitch presentation: https://chatgpt.com/space/page_3c516a8bf3188191b8809a326486f796

## IX. Reflection and proposed next step

## A. Reflection

Planning this project has helped me connect a problem I encounter with older vehicles to the screens and data an app would need. The M5 outline helped narrow the initial scope. Preparing the final outline also showed me the difference between documenting a feature and demonstrating that it works.

## B. Next step

My next step is to test the APK on a physical phone and complete the open verification checklist. I would then ask owners to try saving and finding records before adding more features. Claims about demand, time saved, or willingness to pay require feedback from that pilot.

## References

Massachusetts Institute of Technology. (n.d.-a). MIT App Inventor. https://appinventor.mit.edu/

Massachusetts Institute of Technology. (n.d.-b). Storage: TinyDB. https://ai2.appinventor.mit.edu/reference/components/storage.html#TinyDB

GitHub. (n.d.). About wikis. https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis
