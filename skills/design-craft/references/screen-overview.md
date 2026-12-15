# Compare the product across screens

1. List the pages from the router, navigation and actual workflows. Include distinct nested views, dialogs and important states even if they reuse a URL. Group by task. Use one representative example for repeated records sharing the same layout. Respect narrower requests and access boundaries.
2. Use the existing browser checks, fixtures or capture tools. Capture each view at the same relevant viewport sizes and supported themes with consistent content, language and scroll position. Wait for data and fonts. Use synthetic data and keep private content, URLs and credentials out of the report. Record blocked or missing captures and the reason. Never substitute a mock for a missing real screen.
3. Show the captures together in one local HTML file, grouped by task with width and theme choices and full-size inspection. Reuse an equivalent project report if available. Inspect the result, test the controls and link the file. Keep artifacts outside version control unless requested.
4. Compare equivalent elements side by side. Measure title positions, gutters, control sizes, type and colors where a difference matters. Check repeated actions, names, focus, recovery and responsive transitions in the product. Distinguish intentional variants from inconsistencies. Trace recurring problems to the shared component or token. Report the most consequential differences, their effect and the smallest correction. A review alone never authorizes edits.
5. For implementation, keep a comparable baseline and regenerate from the finished build. Verify changed screens and other consumers against it. State the actual page, state, theme and size coverage, fixture limitations and omissions. Screenshots cannot verify a working interaction.

## Portable viewer

If the project has no equivalent, use [overview.mjs](../overview.mjs) with its adjacent [template](../overview.html). From the design-craft folder run `node overview.mjs /path/to/screens.json /path/to/overview.html` with a fresh output filename. No server or packages are needed. Without Node, produce an equivalent local document with the available tooling.

Create the inventory before capture. Keep each variant in the same order in every row. Supply one local PNG path relative to the JSON file per variant, or `null` for a missing capture. Use unique names and include the source revision, data mode and gaps in the context or notes. Inspect the input yourself because the HTML embeds every supplied image.

```json
{
  "title": "Agenda",
  "context": "Local build 42, fictional events. Dark editor unavailable offline.",
  "variants": ["390 px · Light", "390 px · Dark"],
  "screens": [
    {"name": "Week", "group": "Calendar", "shots": ["week.png", "week-dark.png"]},
    {"name": "Edit", "group": "Calendar", "shots": ["edit.png", null], "note": "Check the save action."}
  ]
}
```
