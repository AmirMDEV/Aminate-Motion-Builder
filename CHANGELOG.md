# Changelog

## 2026-12-11

- Track SDK callback sources and original callable identities; roll back partial registration and retain failed removals for retry.
- Add idempotent full runtime shutdown for host exit and guarded developer reload, including tooltip filter, timer, toast, toolbar, dock, History, and theme cleanup.
- Replace the rich-tooltip static single-shot timer with a parent-owned stoppable timer.
- Add SDK-free lifecycle regression checks and a live repeated reload test with private-memory samples, explicit growth/slope budgets, callback collection checks, and shutdown proof.

## 2026-07-25

- Put the H.264 `40 Seconds to Mocap` premiere video at the top of the public README and GitHub release notes using GitHub's native inline video player.
- Prepared the crash-hardened public patch release as Aminate Motion Builder 0.1.1 Beta without rewriting the existing `v0.1-beta` public tag.
- Removed live-module reloads from startup, launcher, installer, and verification paths so updating Aminate cannot tear down Qt objects underneath MotionBuilder.
- Removed application-wide `QApplication.setStyle()` calls and made dock/theme teardown deferred and idempotent after reproduced `Qt6Widgets.dll` access violations.
- Removed a redundant destroyed-panel callback that could arrive late and clear a newly reopened dock after a stress cycle.
- Added deleted-wrapper guards for Aminate, its launcher toolbar, MotionBuilder host scans, and the History window.
- Changed drag-and-drop updates to merge payload files in place, refresh only safe helper modules, and require one MotionBuilder restart before newly copied code replaces an already loaded build.
- Fixed the drag-and-drop install success message to handle `pathlib.Path` startup-hook results instead of raising a `TypeError` after installation.
- Added focused source, release-ZIP, repeated theme switching, dock close/reopen, and History close/reopen crash gates.
- Stopped live verification scripts from unloading or reimporting Aminate, so package tests exercise the installed module without recreating the crash-prone update path.
- Moved the UI-restore verifier's PySide objects out of MotionBuilder console-global scope after reproducing delayed `kpython.dll` crashes caused by the old test harness cleanup.
- Added current build-27 public screenshots for Scene Cleanup, HIK Mapping, Setup Warnings, Constraints Manager, and History Timeline.
- Replaced the fake workflow heading with real Scene Cleanup, HIK Mapping, Setup Warnings, Constraints, and History tabs that remain clickable in a 220-pixel dock.
- Wired the missing `Use Selected Skeleton` action and moved each workflow's controls into its own readable, scrollable page.
- Added a live Setup Warnings page with immediate setup checks, Body Part/Full Body keying controls, and visible warning history.
- Reflowed long actions and the footer so the full panel remains usable without horizontal scrolling at narrow dock widths.
- Guarded the host tooltip refresh against deleted PySide wrappers so reloading the dock cannot crash MotionBuilder.
- Stopped startup and panel launch from rewriting the tracked native UI snapshot on every run; the file is now captured only when it is missing.
- Fixed Scene Cleaner to preserve ordinary prop markers with any real transform animation key, including a single keyed transform, while still deleting imported junk marker namespaces.
- Replaced the fragile multi-command smoke sequence with focused live MotionBuilder tab and complete-workflow runtime verifiers.
- Fixed `Switch to MotionBuilder UI` so it restores the native host stylesheet and palette captured before Modern mode instead of applying a second Aminate-owned Fusion-style theme.
- Kept MotionBuilder's native Qt style object in place while Modern mode is active, allowing a complete return to normal host chrome without moving the window or replacing the dock layout.
- Replaced the stale snapshot-only theme verifier with live host checks for stylesheet, visible palette roles, theme ownership, window placement, and the real theme-button journey.
- Reflowed the Aminate header into compact title and control rows, and shortened the target-theme button labels so Modern/MotionBuilder switching and Hide Panel remain readable in a small dock.

## 2026-04-26

- Added take-aware Prop Take Offset reapply so stored prop constraint offsets are restored when switching between MotionBuilder takes during a session.
- Verified Prop Take Offset Manager in an empty MotionBuilder scene across two separate takes, with different stored offsets on each take.
- Rebuilt the Aminate Motion Builder 0.1 Beta install package after the multi-take prop offset fix.

## 2026-04-25

- Fixed Constraints Manager preview images so they scale uniformly with letterboxing instead of stretching wide or tall when the Aminate panel is resized
- Changed Scene Cleaner to treat the `Unlabeled_Markers` namespace as junk in full, so imported unlabeled marker groups are deleted even if MotionBuilder stored static sampled transform curves on them
- Expanded Scene Cleaner marker detection for `Unlabeled_Markers:_#` imports and changed prop-marker preservation to require actual changing transform curves, so static markers with single keyed positions are deleted instead of being kept forever
- Fixed Scene Cleaner unlabeled-marker cleanup so markers with translation or rotation animation keys are preserved as prop markers even when MotionBuilder stores those keys on global `Translation`/`Rotation` properties instead of local transform properties
- Improved T-Pose Frame 0 again so source and target characters use a true world-upright Y-axis body stance, align through missing spine/neck slots, key current local transforms instead of stale frame-0 values, and remove target-only optional spine/neck definition slots when retargeting from a simpler source
- Replaced constraint tutorial GIFs with simple imagegen-based static PNG explanation cards and made the Constraints Manager preview scale with the Aminate panel size
- Fixed T-Pose Frame 0 in multi-character retarget scenes so it prefers the active target character over a stale selected source bone, T-poses the linked source and target on frame 0, preserves the source dropdown, and leaves input inactive for a green Definition check before reactivating retarget
- Improved icon-only and weak MotionBuilder tooltips with default-action lookup, parent-panel context fallback, clearer Zero/Flat/Delete Key explanations, and tooltip reanimation throttling to reduce hover flicker
- Fixed Quinn T-Pose Frame 0 validation by aiming arms at MotionBuilder's global X axis, stopping the finger pass from rotating the hand/wrist bones, using skeleton-only Auto Map/T-pose by default, and locking the character definition after a clean characterize
- Reworked MotionBuilder and Aminate tooltips into short explanatory `Title - explanation` help text, added a rich wrapped tooltip popup with a fast open animation, expanded transport/keying/character/constraint tooltip coverage, and verified the live host refreshed 261 tooltip targets
- Fixed the live MotionBuilder viewport T-pose path by disabling active character input before posing, removing the stale stance restore from the button flow, adding strict arm-axis validation, and allowing no-selection Auto Map when one clear humanoid skeleton can be inferred
- Restored compatible roll-bone mapping with a MotionBuilder validation fallback, and fixed T-Pose Frame 0 so stance pose happens before final arm alignment instead of knocking the arms off the X axis
- Fixed Auto Map and T-Pose characterization so invalid roll-bone links are cleared only when MotionBuilder rejects them, and T-Pose Frame 0 re-characterizes after setting stance so the Definition tab can turn fully green
- Fixed Auto Map character naming so new skeleton definitions increment from existing `animate_auto_1`, `animate_auto_2`, etc. instead of reusing the current generated character for a different skeleton
- Improved Auto Map Skeleton so selecting any number of bones or a skinned mesh automatically selects the matching skeleton hierarchy, with clear UI instructions and no required Use Selected Skeleton step
- Replaced the stale MotionBuilder theme restore with a deterministic dark native-style host fallback so the File/Edit toolbar and standard buttons no longer drop to the old Windows-style chrome
- Fixed MotionBuilder startup so Aminate opens directly in the Modern UI, and changed MotionBuilder theme restore to use the live native baseline instead of forcing an old saved layout snapshot
- Added compressed animated constraint tutorial GIF previews with a hover/selection preview panel in Constraints Manager plus a reusable generator script for refreshing the demo assets
- Filtered Constraints Manager to show only user-facing asset-browser constraints such as Position, Rotation, Aim, Parent-Child, Relation, Chain IK, Spline IK, Expression, Path, and Rigid Body, while hiding HIK solvers and character internals
- Added selected-skeleton scoping so Aminate requires a chosen skeleton hierarchy in multi-skeleton scenes, then Auto Map and T-Pose operate only on that selected hierarchy
- Added a Constraints Manager panel for listing MotionBuilder constraints, renaming user constraints to readable Aminate names, keying useful constraint properties at the current time, opening bake/plot options, and using clearer Save To Skeleton / Save To Control Rig language
- Moved the automatic skeleton T-pose to frame 0, stopped rotating feet through toe links, added finger alignment, added green-check status feedback, made Aminate open in Modern by default, and added a collapsible scrollable dock panel for smaller resize widths

## 2026-04-24

- Fixed `T-Pose Frame 1` for skeleton-mode characters by rotating mapped skeleton body segments into a calculated T-pose at frame 1, keying the skeleton channels, and naming Auto Map output as `animate_auto_1`, `animate_auto_2`, and so on
- Improved Auto Map Skeleton with scored humanoid matching for common naming styles such as Unreal side suffixes, Mixamo/HIK-style aliases, Blender side markers, fingers, toes, twist bones, and existing-character remapping
- Added Auto Map reporting plus a single-button `T-Pose Frame 1` action that sends the current characterized character to MotionBuilder stance pose at frame 1 and keys the pose there for mocap and mesh prep
- Added a Definition Manager for saving, loading, renaming, deleting, and refreshing reusable character definition presets from inside Aminate Mobu

## 2026-04-22

- Rebuilt the `Modern` theme from the captured clean-host reference and generated concept with a darker graphite and steel-blue token set across host chrome and Aminate-owned surfaces while leaving the native `MotionBuilder` restore path untouched
- Pushed the `Modern` theme closer to the concept again with darker palette roles, broader dock child surface styling, and abstract-button coverage for remaining host chrome that still looked native
- Tuned the core modern palette and shared host surfaces again so custom-painted viewer and transport lanes inherit a darker blue-gray value range closer to the concept image
- Tightened the Aminate dock rhythm in `Modern` with denser header typography, smaller card padding, more compact action-grid spacing, and a shorter footer so the right panel reads closer to the host concept

## 2026-04-21

- Initial private MotionBuilder repo created
- Added dockable Aminate Mobu host panel
- Added MotionBuilder toolbar button entry
- Added startup bootstrap installer path
- Copied current MotionBuilder package and smoke scripts
- Expanded startup installer to target all detected MotionBuilder version folders
- Documented broader MotionBuilder compatibility strategy
- Retuned the modern MotionBuilder theme to match the supplied full-app reference image more closely
- Refined lower-half modern theme parity for transport controls, pane tabs, splitters, group boxes, and list regions
- Refined modern theme iconography for toolbar chrome, dropdown lanes, separators, and control chips
- Tightened modern theme typography and spacing across the Aminate dock header, cards, button grids, notes, and status areas
- Added an imagegen-based Aminate launcher icon asset and wired the MotionBuilder toolbar button to use text plus icon with package-safe asset copying
- Added the exact full-size transparent Aminate logo PNG at repo root, generated a matching SVG wrapper version, and regenerated toolbar icon sizes from that source
- Added a host-wide easy tooltip pass for Qt-visible MotionBuilder menus, tabs, buttons, panels, and all Aminate controls, and restored the live Aminate launcher plus dock in MotionBuilder
- Corrected theme behavior so `MotionBuilder` restores true native host styling and `Modern` owns the custom Aminate and host chrome restyle
- Added baseline caching and stale-modern recovery so reloading the plugin no longer causes the `MotionBuilder` theme to capture the old modern host restyle as its default
- Retuned modern-theme buttons across the Aminate panel, launcher, host toolbar controls, and donate CTA so the custom mode reads as a more intentionally modern dark UI
- Retuned modern-theme tab headers across both host MotionBuilder panes and Aminate-local tabs with rounder shapes, clearer hover hierarchy, and stronger selected-state separation
- Retuned remaining modern-theme chrome such as dock title bars, dock utility buttons, combo dropdown lanes, popup lists, and status seams to replace more of the lingering native default styling
- Tightened the remaining modern-theme utility chrome again with stronger group-box title chips, menu pressed and separator states, spin-box subcontrols, and status-label styling to reduce the last obvious stock Qt surfaces
- Tightened lower-pane interiors with denser search-field styling, stronger header treatment, and clearer list and tree row hierarchy so the lower workspace matches the polished upper chrome
- Added dock-scoped compact utility overrides so transport, key-control, and other narrow dock controls feel tighter and less like generic full-size form controls
- Added a live MotionBuilder UI snapshot baseline so the `MotionBuilder` theme button can restore the captured current layout instead of only relying on the stock app baseline
- Added automatic one-time baseline layout capture on Aminate startup plus a no-input UIA reference capture tool for the currently open MotionBuilder window
- Added a telnet-friendly live verification helper that proves the captured current MotionBuilder layout restores after switching to Modern and back
- Captured a pure host MotionBuilder full-window reference without Aminate open and generated a modern full-window concept mock that preserves the same layout while modernizing iconography and chrome
# 2026-04-25

- Added Preview Offset Only so prop take offsets can be inspected before any keys are changed.
- Added Prop Take Offset Manager controls for setting selected prop constraint offsets on the current take, all takes, and muting/restoring constraints for setup.
- Renamed the release zip to `Aminate_Motion_Builder_v0.1_BETA.zip` and reshaped it so the main folder only contains the drag-and-drop installer plus the `install_files` folder.
- Updated public links for the `Aminate-Motion-Builder` repository slug.
- Renamed the public-facing product copy to `Aminate Motion Builder` and moved all release videos onto the README main page with the 40-second premiere video first.
- Added quick install instructions to the release notes for the GitHub Releases page.
- Added the public Aminate 0.1 Beta release notes, public README, screenshot references, and drag/drop MotionBuilder installer flow.
- Added `Install_Aminate_Motion_Builder.py` to the install files package so users can drag the installer into the MotionBuilder viewport.
- Updated the source-available license repository link to `https://github.com/AmirMDEV/Aminate-Motion-Builder`.
