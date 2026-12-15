---
name: prusa-mk4-mmu3-print
description: Prepare and inspect print projects and G-code for Bedar's PrusaSlicer, MK4 and MMU3 setup, including previews, filament slots, plates and Prusa Connect handoff. Use for slicing or preparing prints; use SolidCraft skills for CAD geometry changes.
---

# Prusa MK4 / MMU3

Read [local setup](references/local-setup.md) for the recorded equipment, path discovery and known limitations. These are recorded observations, not live printer state. Use current task choices and current profiles over old defaults.

## Model and slice

- Continue editing the existing CAD master. Do not create a new numbered project for every change. Derived STL, print project and G-code may be separate artifacts; link them to the master.
- Prefer SolidCraft MCP/CLI and headless mesh tools over repeated screenshots. Inspect the active MCP document path before editing: a headless server may have a specific file loaded. Saving headlessly does not guarantee an open desktop document refreshes.
- Preserve existing functional details unless the user asks to change them. For the Hedbanz model this includes the original teeth, comfortable edges, magnet pockets and card clearance.
- Check the exported mesh itself: bounds and units, intended components, winding/closure, self intersections or folded faces, thin sections and small details. Watertightness alone does not establish a correct model. Inspect a detail render where a defect was reported.
- Use exact mesh previews without automatic decimation. Use installed `3d-file-toolkit/scripts/info.py` and `render.py` with absolute paths. For native CAD use SolidCraft snapshots. Show an interactive result through T3 HTML tools when requested.
- Keep each requested assembly together on a plate if it fits with the required clearance; create additional plates when it does not. Verify supports, contact area, orientation and adhesion aids in the sliced layers. Do not infer strength or comfort solely from the render.
- If a layout fails validation after sharing, name the superseded download and affected profile in the existing guide and the reply. Link the verified replacement in both places when available.

## Inspect the actual output

Run the read-only helper on the final file:

```powershell
python "${SKILL_DIR}/scripts/preflight.py" "path/to/print.bgcode" --require-png --require-qoi
```

It checks binary block boundaries/CRC32 and decodes embedded images with Pillow. Exit 2 means requested thumbnails are missing; exit 1 means invalid or unsupported input. It reports SHA256 and actual metadata, without changing files or contacting the printer.

- A `thumbnails = ...` setting is not an embedded thumbnail. CLI exports here have contained that setting with zero image blocks. For the current setup require an actual PNG for Connect and QOI for the printer. If missing, generate/export thumbnails through PrusaSlicer GUI or a verified headless embedding workflow, then inspect the final output again. Do not claim a thumbnail was fixed by changing the setting alone.
- Read printer model, nozzle, material and usage from final output. Compare tool commands with expected MMU slots. `T0` is physical slot 1; a stale profile color is not proof of the loaded filament color.
- For an MMU loading fault, match the last successful change in printer history to the exact job's G-code. Check the next numeric `Tn` request and any active slot mapping before identifying the affected slot. If the sequence is uncertain, report that uncertainty.
- Binary MeatPack toolpaths are not decoded by the helper. For tool-command checks use a verified decoding/conversion workflow or inspect an equivalent ASCII export and establish that it came from the same slicing result. Report that limitation when not established. A preflight exit 0 is not a general print-ready certificate.
- Bind review/approval to the exact final artifact with its SHA256. A changed model or slice needs renewed review when the user requested approval before queueing.

## Queue and print

Bedar explicitly asked to inspect and approve model changes before anything is put in the queue. Honor that requirement for this workflow. Continue authorized local preparation without repeatedly requesting permission.

Only upload, alter the queue or start when the current request or existing approval covers that action and artifact. Before starting, obtain confirmation that the bed is empty unless already confirmed for this job; a previous job's confirmation does not apply after another print. Verify the selected printer and job, submit once, and inspect its state before retrying an ambiguous response. For multiple plates the bed must be cleared between prints. Keep an ongoing print untouched during research or tool setup.
