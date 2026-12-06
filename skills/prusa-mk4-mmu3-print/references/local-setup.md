# Bedar's print setup

Recorded 2026-12-06. These observations are not live printer state. Keep model paths, printer addresses, credentials and current job details outside the skills repository.

- Printer: Original Prusa MK4 with MMU3; profile model `MK4ISMMU3`, nozzle 0.4 mm, nominal bed 250 x 210 mm. Verify the selected printer before sending.
- Physical filament slot 1 corresponds to G-code `T0`. Do not infer the loaded material or color from a stale profile icon.
- PrusaSlicer 2.9.7 was tested on Windows. Locate `prusa-slicer.exe` and sibling `prusa-slicer-console.exe` through the installed app or PATH; the standard installation is under `Program Files/Prusa3D/PrusaSlicer`.
- SolidCraft's standard Windows CLI is under `Program Files/SolidCraft/solidcraft-cli.exe`.
- The local Python 3.13 environment used for verification has NumPy and Pillow. Check dependencies on another machine; the preflight helper needs Python 3.10+ and Pillow with QOI support (Pillow 9.5+). The tests write QOI fixtures and require Pillow 11.3+. Local mesh previews use NumPy and no cloud service.
- Resolve installed skill folders dynamically; do not assume a particular username or clone location. The toolkit scripts sit beside its SKILL.md, under `scripts/`.
- SolidCraft modeling, editing and checking skills are included separately. Prefer their current bundled MCP references after an app upgrade.

## Model editing and rendering

Continue the existing project master and resolve its actual location from the task. Before modifying a headless MCP document, inspect its current path. A desktop window may still show an earlier saved state.

For the Hedbanz design, preserve the original teeth, comfortable edges, magnet pockets and card clearance unless the user requests changes. Keep project dimensions and approval records beside that project, outside this collection. A prior project's approved flag does not authorize newly changed geometry or G-code.

`solidcraft-cli snapshot <master.sc> --out <image.png> --view bottom --width 1500 --height 1100 --no-grid --no-axes` works headlessly. Pass camera JSON through a subprocess argument list to avoid PowerShell quote mangling.

## Thumbnail limitation

PrusaSlicer CLI exports in this setup contained thumbnail settings but no payload. Export through the GUI or a verified headless embedding workflow, then inspect the final file before claiming previews are present.

The preflight helper reads ASCII G-code and binary version 1 blocks. It validates PNG/JPEG/QOI image payloads. Heatshrink metadata and MeatPack toolpaths are not decoded; the report explicitly exposes these limitations. A successful read does not prove the sliced geometry, material mapping or print authorization.

Binary format reference: https://github.com/prusa3d/libbgcode/blob/main/doc/specifications.md
