# Project Car Maintenance
## Formal Project Outline Report

Alexander Carvajal  
COM-437 — Android Programming for Beginners  
December 13, 2026  
Documentation version 0.3

**Status:** Design proposal. The app has not been built.

## I. Project description

### A. Purpose

Project Car Maintenance is a proposed Android app that would help owners of older vehicles organize repairs, maintenance history, and parts information. I chose this project because working on older cars often involves keeping track of discontinued parts and remembering what work has already been completed.

### B. Intended users and scope

The initial audience is individual owners who maintain or restore their own vehicles. The first version would provide a local vehicle, maintenance, and parts log. Supplier searches, cloud backup, and automated compatibility matching would remain future work.

### C. Current status

The project is at the documentation and design stage. I have not built the app yet. The repository initially contained a short concept README. This report expands the M5 outline and records the proposed functionality, wireframes, and remaining work. No APK, device test results, or completed software release is available.

## II. Problem addressed

### A. Scattered repair information

A vehicle owner may keep receipts, part numbers, and repair notes in different places. This makes it difficult to review service history or find a supplier while working on a car. The proposed app would link these records to the correct vehicle.

### B. Example use

Before visiting a salvage yard, an owner could open a saved parts entry and review its part number, supplier notes, and possible donor vehicle. Compatibility information would remain a user-entered research note. The owner would still need to verify fitment before purchasing or installing a part.

### C. Success criteria

A useful prototype would let a user save a maintenance entry, reopen it after restarting the app, and keep records for separate vehicles distinct. These are acceptance criteria to test, not results already achieved.

## III. Platform

### A. Target environment

The target platform is Android on a phone or tablet. The app would support touch-based entry and offline access to previously saved records. Specific Android version support will depend on the selected development tool and testing.

### B. Development tool decision

The M5 outline proposed Android Studio, but the final rubric explicitly mentions a block editor, Canvas, sound, arrangements, and sensors. MIT App Inventor aligns with that terminology. I need to confirm the required tool with the instructor before implementation. This report does not claim that a native Java project satisfies a block-editor requirement.

## IV. Front-end and back-end support

### A. Front end

The interface would include a vehicle list, vehicle details, maintenance history, an entry form, and a parts list. Clearly labeled buttons would open a selected vehicle, add an entry, save changes, or cancel. Forms would display specific messages for missing or invalid values.

### B. Local data and application logic

Each vehicle would have a unique ID. Maintenance and parts entries would store that ID so the app can display the correct history. The proposed local data layer would handle saving and retrieving records without a cloud server or account. Android Studio could use Room, which supports structured local persistence (Android Developers, n.d.). An App Inventor implementation would need an appropriate local-storage component and block logic.

### C. Future services and privacy

Optional backup could become a later feature after a storage service and access controls are designed. A salvage-yard location feature would request location only when the user chooses to capture it. The initial design does not require continuous location tracking or uploading personal records.

## V. Functionality

### A. Vehicle records

Allow entry of year, make, model, and mileage. Validate required fields and prevent negative mileage. Use the selected vehicle ID when loading its related records.

### B. Maintenance and parts

Allow maintenance dates, mileage, descriptions, and costs. Allow part names, part numbers, supplier information, costs, and notes. Add editing and deletion after the basic save-and-display workflow works. Reject invalid costs and explain why an entry cannot be saved.

### C. Events, arguments, and variables

A save action would read the entered values, pass the selected vehicle ID and record values to a validation routine, and save only valid entries. Variables would include the selected vehicle ID and current form values. If App Inventor is required, the submitted project must demonstrate actual event blocks, procedures with parameters, and variables.

### D. Optional component behaviors

Proposed additions include a user-selected part image, a Canvas graphic summarizing recorded spending, an optional save-confirmation sound, and user-requested location capture. These additions need implementation and testing. Including their names in this outline does not satisfy the rubric by itself.

## VI. Design and wireframes

### A. Screen sequence

The wireframes show a user selecting a vehicle, opening its details, and entering a maintenance record. A successful save would return the user to the relevant history. Cancel would leave the stored data unchanged.

### B. Visual approach

Use readable labels, consistent spacing, and controls grouped by task. Display costs and mileage with clear units. Provide text confirmation so a sound is never the only way to know whether a save succeeded.

### C. Wireframe status

Figure 1 contains original design illustrations with sample data. The screens represent the intended interface and do not show an implemented application.

![Original proposed app wireframes](https://raw.githubusercontent.com/Mitsu3K/Project-Car-Maintenance/main/docs/wireframes.svg)

*Figure 1. Original wireframes with sample data, not working app screenshots.*

## VII. Version changelog and progress

### A. Previous documentation, version 0.1

The initial repository established the project name and a short description of the car maintenance concept.

### B. M5 documentation, version 0.2

The M5 update expanded the scope into vehicle, maintenance, and parts records. It added proposed screens, local-storage considerations, validation requirements, and a changelog. It identified all app features as planned.

### C. Current documentation, version 0.3

This final-assignment outline adds a formal structure, the problem statement, platform decision, front-end and back-end support, original wireframes, and a reflection. It also identifies the rubric requirements that remain incomplete. Version 0.3 describes documentation progress, not a software release.

### D. Future software milestones

Confirm the development tool, build the core log, verify data persistence and validation, then implement the required components. After testing, export the APK and the correct source project format. Update the changelog with actual results before describing the program as complete.

## VIII. Verification and portfolio publication

### A. Verification plan

Check adding and reopening a vehicle, saving maintenance under two different vehicles, required-field validation, negative-value rejection, and offline record access. Test all required UI components and event behaviors on the selected platform. Record the device or emulator and the outcome of each check.

### B. Repository and Wiki

Document the outline in the GitHub README and publish the outline in the repository Wiki. GitHub distinguishes the README overview from longer Wiki documentation (GitHub, n.d.). Preserve the M5 outline as a prior documentation stage and confirm that the repository meets the GitHub Classroom requirement.

### C. Final portfolio files

The required portfolio includes the app name, reflection, APK, source ZIP, and a QR code that points to the downloadable APK. A QR code cannot serve as a working app download until the APK exists at a stable accessible URL. These app-package items remain incomplete.

### D. Links

Repository: https://github.com/Mitsu3K/Project-Car-Maintenance
README: https://github.com/Mitsu3K/Project-Car-Maintenance/blob/main/README.md
Wiki destination: https://github.com/Mitsu3K/Project-Car-Maintenance/wiki
Pitch presentation: https://chatgpt.com/space/page_3c516a8bf3188191b8809a326486f796

## IX. Reflection and proposed next step

### A. Reflection

Planning this project has helped me connect a problem I encounter with older vehicles to the screens and data an app would need. The M5 outline helped narrow the initial scope. Preparing the final outline also showed me the difference between documenting a feature and demonstrating that it works.

### B. Next step

My next step is to confirm the development platform and build the smallest usable maintenance log. I would ask a few owners to try saving and finding records before adding more features. Any claim about demand, time saved, or willingness to pay would require feedback and evidence from that pilot.

## References

Android Developers. (n.d.). Save data in a local database using Room. https://developer.android.com/training/data-storage/room

GitHub. (n.d.). About wikis. https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis
