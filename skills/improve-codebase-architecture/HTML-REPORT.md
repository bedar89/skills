# Offline architecture report

Write one HTML file in a fresh temporary output directory outside the examined
repository. Use inline CSS and HTML or SVG for diagrams. The file must remain
readable with JavaScript disabled and without network access. No remote
scripts, styles, fonts, images, imports, or fetches.

Use the harness theme variables with offline fallbacks so the same report is
readable in both light and dark presentation modes.

Escape all labels, paths, and excerpts as text before inserting them into HTML
or SVG. Escape `&`, `<`, `>`, and quotes where relevant to the context. Never
insert repository content as raw markup, executable code, or event handlers.
Omit secrets and private transcript content.

## Content

Start with repository, source revision when available, date, and scope. List
unexamined areas. Give each candidate an article with evidence paths, problem,
proposed change, expected benefits, risk, verification, recommendation strength,
and before/after diagrams. Clearly label hypothetical results. Finish with one
recommended next step, or explain why no change is justified.

Keep the project's existing terminology. Use the design reference to explain
structure, not to rename services, APIs, or product concepts.

## Static scaffold

Replace the example content and diagram labels. Add candidate articles only
when they are supported by evidence. CSS boxes are sufficient for small call
flows; use inline SVG for relationships that need arrows. Diagram differences
need a textual explanation as well as color.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Architecture review</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; color: var(--foreground, #17212b); font: 16px/1.6 system-ui, sans-serif; }
  main { max-width: 70rem; margin: auto; padding: 1.5rem 0; }
  article { margin: 2rem 0; padding: 1.25rem; border: 1px solid var(--border, #cbd5df);
            border-radius: .75rem; background: var(--card, #f8fafc);
            color: var(--card-foreground, #17212b); }
  .pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
  .diagram { border: 1px solid #94a3b8; padding: 1rem; border-radius: .5rem; }
  .module { padding: .5rem; border: 1px solid #64748b; margin: .5rem 0; }
  .deep { border-width: 3px; }
  code, p, li, h1, h2, h3, .module { overflow-wrap: anywhere; }
  svg { max-width: 100%; height: auto; }
  @media (max-width: 42rem) { .pair { grid-template-columns: 1fr; } }
</style>
<main>
  <h1>Architecture review</h1>
  <p>Repository, revision, date, examined paths and limits.</p>
  <article id="candidate-1">
    <h2>Candidate title</h2>
    <p>Recommendation strength and evidence paths.</p>
    <div class="pair">
      <section class="diagram" aria-label="Current structure">
        <h3>Before</h3>
        <div class="module">Caller</div>
        <p>Calls through an extra forwarding step.</p>
        <div class="module">Forwarder</div>
        <div class="module">Implementation</div>
      </section>
      <section class="diagram" aria-label="Proposed structure">
        <h3>After, proposed</h3>
        <div class="module">Caller</div>
        <div class="module deep">Implementation behind one interface</div>
      </section>
    </div>
    <p>Problem, proposed change, expected benefit, risk and verification.</p>
  </article>
  <section>
    <h2>Recommended next step</h2>
    <p>One supported recommendation, or no justified change.</p>
  </section>
</main>
</html>
```

## Verify the actual file

Read back the generated HTML and render that same file with the approved local
harness route. Check the diagrams, escaped labels, and long paths at narrow
width. Verify that every resource is inline. If safe rendering is unavailable,
keep that verification open instead of treating a source inspection as a
rendered result. Start no server and upload no private content.

Adapted from Matt Pocock's `HTML-REPORT.md` at commit
`fe3b143d813e0d9f0b22531e4e4c5f239745d643`. The CDN-dependent scaffold is
replaced with static inline resources. See [LICENSE](LICENSE).
