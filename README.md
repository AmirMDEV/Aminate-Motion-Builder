# Aminate Motion Builder

## Watch: 40 Seconds to Mocap

https://github.com/user-attachments/assets/854a48d0-f2cf-4207-86ac-8f107cbc595b

[Open or download the H.264 video](https://github.com/AmirMDEV/Aminate-Motion-Builder/releases/download/v0.1.1-beta/40_Seconds_to_Mocap.mp4)

Aminate Motion Builder is a MotionBuilder helper for cleaning mocap scenes, preparing HumanIK character definitions, building frame-zero T-poses, managing constraints, and making common MotionBuilder workflows easier to understand.

This is the public beta repository for **Aminate Motion Builder 0.1.1 Beta**.

## Install

1. Download the latest release zip: `Aminate_Motion_Builder_v0.1.1_BETA.zip`.
2. Unzip it.
3. Open the `Aminate_Motion_Builder_Install_Files` folder.
4. Drag `Install_Aminate_Motion_Builder.py` into the MotionBuilder viewport.
5. Aminate installs its startup hook, opens the Aminate panel, and loads automatically on future MotionBuilder launches.

Manual fallback:

1. Open MotionBuilder's Python Editor.
2. Run `install_files/install_motionbuilder_startup.py`.
3. Run `install_files/launch_aminate_mobu.py`.

## More Feature Videos

### Developer lifecycle and RAM regression

Normal launch and installation reuse the loaded build. Restart MotionBuilder
once when adopting lifecycle support from an older build. Thereafter the explicit
`launch_aminate_mobu.reload_runtime()` developer command detaches registered SDK
callbacks by their original identities, removes the tooltip filter, stops owned
timers, closes Aminate and History UI, restores the host theme, and drains Qt
deferred deletion before reloading. Run it on the host UI thread from the Python
editor or bridge, never from an Aminate signal handler. It does not edit the scene.

Run the automated regression in an existing MotionBuilder process:

```python
import runpy
test = runpy.run_path(r"C:\path\to\Aminate-Motionbuilder\tools\verify_reload_ram_runtime.py")
test["run"](cycles=20, warmup=3, report_path=r"C:\temp\aminate-reload-ram.json")
```

The report records PID, source, working set and private bytes after GC for every
measured cycle. It fails on retained old callbacks, duplicate docks/toolbars,
incomplete repeated shutdown, private growth above 32 MiB, or a private-memory
regression slope above 1 MiB per cycle after warmup. Budgets are explicit arguments;
working set is diagnostic because the host and OS can retain shared pages. The
test leaves Aminate open. It does not prove native application exit; verify that
separately in a disposable host session. SDK-free callback checks run with
`python tools/test_runtime_lifecycle.py`.

### Auto Map Skeleton And T-Pose Frame 0

[Open the Auto Map and T-Pose video](https://github.com/AmirMDEV/Aminate-Motion-Builder/releases/download/v0.1.1-beta/Mobu_Automap_and_Tpose.mp4)

### Scene Cleaner

[Open the Scene Cleaner video](https://github.com/AmirMDEV/Aminate-Motion-Builder/releases/download/v0.1.1-beta/Mobu_Scene_Cleaner.mp4)

## Screenshots

### Scene Cleanup

![Aminate Scene Cleanup workflow](docs/screenshots/aminate-scene-cleanup.png)

### HIK Mapping

![Aminate HIK Mapping workflow](docs/screenshots/aminate-hik-mapping.png)

### Setup Warnings

![Aminate Setup Warnings workflow](docs/screenshots/aminate-setup-warnings.png)

### Constraints Manager

![Aminate Constraints Manager workflow](docs/screenshots/aminate-constraints-manager.png)

### History Timeline

![Aminate History Timeline](docs/screenshots/aminate-history-timeline.png)

### Modern UI Overview

![Aminate modern UI](docs/screenshots/aminate-modern-ui.png)

### Native MotionBuilder Reference

![MotionBuilder clean host reference](docs/screenshots/motionbuilder-clean-host-reference.png)

### Constraint Explanation Cards

![Constraint preview cards](docs/screenshots/constraint-preview-cards.png)

## Main Features

### Workflow Tabs

Aminate separates its tools into five real workflow tabs: Scene Cleanup, HIK Mapping, Setup Warnings, Constraints, and History. The tabs remain reachable in a narrow dock and each page scrolls independently, so switching workflows does not move or replace the MotionBuilder layout.

### Scene Cleaner

Scene Cleaner removes common import clutter so a MotionBuilder scene is easier to work with before characterization or retargeting.

It can:

- delete user cameras created during imports;
- remove unused unlabeled markers;
- preserve markers that appear to carry useful animated prop motion;
- rename preserved prop markers with clear names;
- keep cleanup actions inside one visible panel.

### Auto Map Skeleton

Auto Map Skeleton is designed for scenes with one or more humanoid skeletons.

It can:

- read the selected skeleton, selected bone, or selected skinned mesh;
- infer the correct hierarchy from that selection;
- create numbered character definitions such as `animate_auto_1`, `animate_auto_2`, and `animate_auto_3`;
- map common hips, spine, neck, head, arm, hand, leg, foot, toe, finger, twist, and roll-bone naming patterns;
- reduce the extra manual setup usually needed before using MotionBuilder Character Controls.

### T-Pose Frame 0

T-Pose Frame 0 prepares a character for cleaner MotionBuilder definition and retargeting.

It can:

- place the selected character into a T-pose on frame 0;
- key the result on frame 0 only;
- keep the character upright instead of leaning forward;
- help source and target characters match before using one as the other's source.

### Definition Manager

Definition Manager keeps reusable skeleton definitions inside Aminate.

It can:

- save a working skeleton definition;
- load a saved definition quickly;
- rename definitions;
- remove old definitions;
- reduce repeated setup when working with similar rigs.

### Setup Warnings

Setup Warnings checks the current HumanIK setup and keeps the important warnings visible inside Aminate.

It can:

- check the current character setup immediately;
- warn when a character definition still needs to be locked;
- warn when the control rig keying mode does not match the intended transform workflow;
- switch the active character between Body Part and Full Body keying modes;
- retain a readable warning history on the Warnings tab.

### Constraints Manager

Constraints Manager gives a clearer interface for MotionBuilder constraint workflows.

It focuses on useful MotionBuilder constraint types such as:

- Parent/Child;
- Position;
- Rotation;
- Scale;
- Aim;
- Three Points;
- Mapping;
- Multi-Referential;
- Range;
- Chain IK;
- Spline IK;
- Expression;
- Path;
- Rigid Body;
- Relation-style workflows.

It can:

- list useful constraints without showing unrelated character solver objects;
- give short visual explanations for what each constraint is for;
- rename constraints into easier names;
- key constraint settings and selected properties;
- open bake/plot workflows for saving results back to a skeleton or control rig.

### Prop Take Offset Manager

Prop Take Offset Manager helps with the common mocap prop problem where a prop constraint works on one take, then breaks on another take because the prop starts in a different place.

It can:

- store selected prop constraint offsets on the current take;
- preview the detected prop offset before any keys are changed;
- loop through all takes and store take-specific offsets;
- temporarily mute selected constraints while the prop is positioned for setup;
- restore the selected constraints after setup;
- key useful offset, active, and weight properties so each take can keep its own setup.

The intended workflow is:

1. Go to the take that needs fixing.
2. Select the prop constraint in Aminate's Constraints Manager.
3. Place the prop correctly.
4. Click `Preview Offset Only` to check the detected values.
5. Click `Set Offset For This Take`.
6. Repeat on other takes, or use `Set Offset For All Takes` once the setup is ready.

### Modern UI

Aminate can switch into a modern MotionBuilder-style UI.

It can:

- open the Aminate panel on startup;
- switch to the Modern UI by default after installation;
- restyle Aminate-owned controls;
- modernize themeable MotionBuilder chrome where the plugin layer can safely do so;
- return to the exact native MotionBuilder stylesheet and palette captured before Modern mode, without moving the window or replacing the dock layout.

### Rich Tooltips

Aminate adds clearer tooltip explanations for buttons and icon-only tools.

The tooltip pass is intended to explain the action in plain language rather than only repeating the button label.

### History Timeline

History Timeline gives MotionBuilder a safer snapshot workflow.

It can:

- save full-scene snapshots beside the current writable scene;
- restore earlier snapshots;
- mark important milestones;
- branch from an older state;
- cap snapshot counts;
- run Auto History for ongoing protection.

## Compatibility

- Autodesk MotionBuilder with Python support.
- Tested primarily against MotionBuilder 2026.
- Qt support prefers `PySide6` and falls back to `PySide2`.
- Startup install targets detected MotionBuilder version folders under `Documents\MB`.

## License

Aminate is proprietary source-available software.

You may use and redistribute unmodified copies under the included license. You may not fork, modify, rebrand, publish modified copies, or create derivative versions without written permission from Amir Mansaray.

See [LICENSE](LICENSE).

## Credit

Built by Amir Mansaray.

- Follow Amir: <https://followamir.com>
- Donate: <https://www.paypal.com/donate/?hosted_button_id=2U2GXSKFJKJCA>
