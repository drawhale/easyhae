#!/usr/bin/env python3
"""Build assets/components.html: every form easyhae provides, on one page.

The page is generated from assets/template.html so its styles and scripts never drift:
the template's demo sections are kept (each gets a "Form:" line naming its markup), and the
forms the template doesn't demo are appended. Run after changing the template:

    python3 scripts/build_components.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "assets" / "template.html"
OUT = ROOT / "assets" / "components.html"


def tag(form, markup):
    return '        <p class="form-tag"><small>Form: %s · <code>%s</code></small></p>\n' % (form, markup)


# Template demo sections: id → (TOC label, form, markup)
EXISTING = {
    "numbers": ("KPI tiles", "KPI tiles", ".kpis > .kpi"),
    "how": ("Diagram", "Mermaid diagram, linked highlight, expert level", 'pre.mermaid[data-links][data-tips] · [data-link] · [data-level="expert"]'),
    "speed": ("Chart", "Chart with its data table", "canvas[data-chart] + script.chart-spec + details.chart-data"),
    "try": ("Simulator", "Simulator", "figure.sim"),
    "pages": ("Table", "Sortable, searchable table", "table.data[data-sortable][data-filter]"),
    "steps": ("Step-through", "Step-through diagram", "figure.stepper + pre.mermaid[data-steps]"),
    "fill": ("Step simulator", "Step simulator", "figure.sim.sim-steps"),
    "faq": ("Details", "Collapsible detail", "details > summary"),
    "sources": ("Sources", "Sources (always last)", "section.sources"),
}

NEW_SECTIONS = '''
      <section>
        <h2 id="text" data-toc="Text">Callouts and lists carry examples, analogies, warnings and steps</h2>
''' + tag("Callouts, numbered steps, bullet list", ".callout.example / .analogy / .warn · ol.steps · ul") + '''        <div class="callout example"><span class="label">Example</span><p>Product #42 was opened 1,200 times yesterday; the server built the page once.</p></div>
        <div class="callout analogy"><span class="label">Analogy</span><p>The cache is the shelf by the counter: the clerk only walks to the stockroom when the shelf is empty.</p></div>
        <div class="callout warn"><span class="label">Warning</span><p>Never cache the checkout page; it holds personal data.</p></div>
        <ol class="steps">
          <li>Save the new price in the admin screen.</li>
          <li>Check that the warning banner doesn't appear.</li>
          <li>Open the product page and confirm the new price.</li>
        </ol>
        <ul>
          <li>Product and category pages are cached.</li>
          <li>Search results are cached for 60 s only.</li>
          <li>Checkout is never cached.</li>
        </ul>
      </section>

      <section>
        <h2 id="compare" data-toc="Comparison table">A shared cache costs a server but keeps every instance in step</h2>
''' + tag("Comparison table (options as columns, chosen last), Pros / Cons toggles", 'table.data.compare.pick · td[data-eval="pro|con"]') + '''        <div class="table-wrap">
          <table class="data compare pick">
            <caption>The shared cache wins on consistency and pays with one more server to run</caption>
            <thead><tr><th>Criterion</th><th>No cache</th><th>Per-instance memory</th><th>Shared cache</th></tr></thead>
            <tbody>
              <tr><td>Repeat load</td><td class="num" data-eval="con">420 ms</td><td class="num" data-eval="pro">35 ms</td><td class="num">40 ms</td></tr>
              <tr><td>Same price on every instance</td><td data-eval="pro">Always</td><td data-eval="con">Up to 300 s apart</td><td data-eval="pro">Always</td></tr>
              <tr><td>Extra servers to run</td><td data-eval="pro">None</td><td data-eval="pro">None</td><td data-eval="con">One</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <section>
        <h2 id="states" data-toc="State grid">After a price change, each page catches up on its next visit</h2>
''' + tag("State grid (items × ordered steps)", 'table.data.states · td[data-state="key|on|partial|risk"]') + '''        <div class="table-wrap">
          <table class="data states">
            <caption>Only the product page refills at once; search waits for its 60 s expiry</caption>
            <thead><tr><th rowspan="2">Page</th><th colspan="2">Price change</th><th colspan="2">After</th></tr>
              <tr><th>Saved</th><th>Key cleared</th><th>Next visit</th><th>+60 s</th></tr></thead>
            <tbody>
              <tr><th scope="row">Product</th><td data-state="on">Old copy</td><td data-state="partial">Empty</td><td data-state="key">New price</td><td data-state="key">New price</td></tr>
              <tr><th scope="row">Category</th><td data-state="on">Old copy</td><td data-state="partial">Empty</td><td data-state="key">New price</td><td data-state="key">New price</td></tr>
              <tr><th scope="row">Search</th><td data-state="on">Old copy</td><td data-state="risk">Stale</td><td data-state="risk">Stale</td><td data-state="key">New price</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <section>
        <h2 id="stepline" data-toc="Step line">People change the price; the system clears and refills the cache</h2>
''' + tag("Step line (short linear process with who does each step)", 'ol.stepline > li > .who + b + p · li[data-kind="auto"]') + '''        <ol class="stepline">
          <li><span class="who">Admin</span><b>Saves the new price</b><p>In the admin screen, product #42.</p></li>
          <li data-kind="auto"><span class="who">Automatic</span><b>Clears the cache key</b><p>The old copy is deleted within a second.</p></li>
          <li><span class="who">Visitor</span><b>Opens the product</b><p>The request misses the cache and goes to the server.</p></li>
          <li data-kind="auto"><span class="who">Automatic</span><b>Refills the cache</b><p>Every later visitor gets the new price in 40 ms.</p></li>
        </ol>
      </section>

      <section>
        <h2 id="branches" data-toc="Git graph">A cache setting change ships on a release branch</h2>
''' + tag("Git graph (Mermaid gitGraph)", "pre.mermaid with gitGraph") + '''        <figure>
          <div class="fig-title">The release branch is cut, fixed once, and merged back</div>
          <pre class="mermaid">
gitGraph
  commit id: "TTL 300 s"
  branch release
  commit id: "fix: search TTL"
  checkout main
  commit id: "next feature"
  merge release
</pre>
        </figure>
      </section>
'''


def main():
    s = TEMPLATE.read_text()
    s = s.replace("<title>Caching makes repeat page loads about 10× faster</title>",
                  "<title>easyhae components</title>", 1)
    s = s.replace("<h1>Caching makes repeat page loads about 10× faster</h1>",
                  "<h1>Every form easyhae provides, on one page</h1>", 1)
    s = s.replace("<p class=\"subtitle\">How the shop's product page loads · Dec 2026</p>",
                  "<p class=\"subtitle\">Component gallery · generated from template.html by scripts/build_components.py</p>", 1)
    for sid, (toc, form, markup) in EXISTING.items():
        m = re.search(r'(<h2 id="%s"[^>]*>.*?</h2>\n)' % sid, s)
        if not m:
            raise SystemExit("template section #%s not found" % sid)
        h2 = re.sub(r' data-toc="[^"]*"', "", m.group(1)).replace('<h2 id="%s"' % sid, '<h2 id="%s" data-toc="%s"' % (sid, toc), 1)
        s = s[:m.start()] + h2 + tag(form, markup) + s[m.end():]
    anchor = '\n      <section>\n        <h2 id="faq"'
    if anchor not in s:
        raise SystemExit("FAQ section not found")
    s = s.replace(anchor, NEW_SECTIONS + anchor, 1)
    s = s.replace("<!doctype html>", "<!doctype html>\n<!-- Generated by scripts/build_components.py from template.html. Edit those, not this file. -->", 1)
    OUT.write_text(s)
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
