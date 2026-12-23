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


CHARTS = """
      <section>
        <h2 id="charts" data-toc="More charts">Most loads are fast; the slow tail is checkout and search</h2>
""" + tag("Histogram, multi-series line, doughnut, scatter", 'script.chart-spec "type": "bar" (bins) | "line" | "doughnut" | "scatter"') + """        <figure>
          <div class="fig-title">Two in three product-page loads finish within 50 ms</div>
          <div class="fig-sub">Share of loads by time, 50 ms bins, Dec 2026</div>
          <div class="chart-box"><canvas data-chart aria-label="Histogram of load times: 62% under 50 ms" role="img"></canvas></div>
          <script type="application/json" class="chart-spec">
            {"type": "bar", "labels": ["0–50 ms", "50–100", "100–150", "150–200", "200+"],
             "series": [{"name": "Share of loads", "data": [62, 21, 7, 4, 6]}], "unit": "%"}
          </script>
          <details class="chart-data"><summary>Data table</summary>
            <table class="data"><thead><tr><th>Load time</th><th class="num">Share (%)</th></tr></thead>
              <tbody><tr><td>0–50 ms</td><td class="num">62</td></tr><tr><td>50–100 ms</td><td class="num">21</td></tr><tr><td>100–150 ms</td><td class="num">7</td></tr><tr><td>150–200 ms</td><td class="num">4</td></tr><tr><td>200 ms or more</td><td class="num">6</td></tr></tbody></table>
          </details>
        </figure>
        <figure>
          <div class="fig-title">Product pages climbed to 85% hits; search stays near 30%</div>
          <div class="fig-sub">Weekly cache hit rate (%), last six weeks</div>
          <div class="chart-box"><canvas data-chart aria-label="Hit rate by week: product rises to 85%, search stays near 30%" role="img"></canvas></div>
          <script type="application/json" class="chart-spec">
            {"type": "line", "labels": ["W1", "W2", "W3", "W4", "W5", "W6"],
             "series": [{"name": "Product", "data": [61, 66, 72, 78, 83, 85]}, {"name": "Search", "data": [28, 30, 29, 31, 30, 31]}],
             "highlight": "Product", "unit": "%", "yMin": 0, "yMax": 100, "threshold": {"value": 80, "label": "Target 80%"}}
          </script>
          <details class="chart-data"><summary>Data table</summary>
            <table class="data"><thead><tr><th>Week</th><th class="num">Product (%)</th><th class="num">Search (%)</th></tr></thead>
              <tbody><tr><td>W1</td><td class="num">61</td><td class="num">28</td></tr><tr><td>W2</td><td class="num">66</td><td class="num">30</td></tr><tr><td>W3</td><td class="num">72</td><td class="num">29</td></tr><tr><td>W4</td><td class="num">78</td><td class="num">31</td></tr><tr><td>W5</td><td class="num">83</td><td class="num">30</td></tr><tr><td>W6</td><td class="num">85</td><td class="num">31</td></tr></tbody></table>
          </details>
        </figure>
        <figure>
          <div class="fig-title">The cache answers 85 of every 100 product-page requests</div>
          <div class="fig-sub">Product-page requests by where they were answered, Dec 2026</div>
          <div class="chart-box h-sm"><canvas data-chart aria-label="85% answered by cache, 15% by server" role="img"></canvas></div>
          <script type="application/json" class="chart-spec">
            {"type": "doughnut", "labels": ["Cache", "Server"], "series": [{"name": "Requests", "data": [85, 15]}], "unit": "%"}
          </script>
          <details class="chart-data"><summary>Data table</summary>
            <table class="data"><thead><tr><th>Answered by</th><th class="num">Share (%)</th></tr></thead>
              <tbody><tr><td>Cache</td><td class="num">85</td></tr><tr><td>Server</td><td class="num">15</td></tr></tbody></table>
          </details>
        </figure>
        <figure>
          <div class="fig-title">Bigger pages load slower, but checkout is slow for another reason</div>
          <div class="fig-sub">Page size vs. median load time, one point per page type; further right is bigger, further up is slower</div>
          <div class="chart-box"><canvas data-chart aria-label="Scatter of page size against load time; checkout is an outlier" role="img"></canvas></div>
          <script type="application/json" class="chart-spec">
            {"type": "scatter", "xLabel": "Page size (KB)", "yLabel": "Median load (ms)", "xUnit": " KB", "unit": " ms", "xMin": 0, "xMax": 350, "yMin": 0,
             "series": [{"name": "Page types", "data": [[120, 40], [180, 55], [240, 95], [300, 120], [90, 260, "Search"], {"x": 60, "y": 410, "label": "Checkout"}]}],
             "highlight": "Checkout"}
          </script>
          <details class="chart-data"><summary>Data table</summary>
            <table class="data"><thead><tr><th>Page type</th><th class="num">Size (KB)</th><th class="num">Median load (ms)</th></tr></thead>
              <tbody><tr><td>Product</td><td class="num">120</td><td class="num">40</td></tr><tr><td>Home</td><td class="num">180</td><td class="num">55</td></tr><tr><td>Category</td><td class="num">240</td><td class="num">95</td></tr><tr><td>Brand</td><td class="num">300</td><td class="num">120</td></tr><tr><td>Search</td><td class="num">90</td><td class="num">260</td></tr><tr><td>Checkout</td><td class="num">60</td><td class="num">410</td></tr></tbody></table>
          </details>
        </figure>
      </section>
"""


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
    try_anchor = '\n      <section>\n        <h2 id="try"'
    if try_anchor not in s:
        raise SystemExit("simulator section not found")
    s = s.replace(try_anchor, CHARTS + try_anchor, 1)
    anchor = '\n      <section>\n        <h2 id="faq"'
    if anchor not in s:
        raise SystemExit("FAQ section not found")
    s = s.replace(anchor, NEW_SECTIONS + anchor, 1)
    s = s.replace("<!doctype html>", "<!doctype html>\n<!-- Generated by scripts/build_components.py from template.html. Edit those, not this file. -->", 1)
    OUT.write_text(s)
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
