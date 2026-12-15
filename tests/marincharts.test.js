// Tests of the chart layout in shared/marincharts.js.  Run: node --test tests/marincharts.test.js
const test = require("node:test");
const assert = require("node:assert");
const { normalize, layout, ticks, wrap, rows, formatValue, summarize, describe } = require("../shared/marincharts.js");

const spec = (kind, labels, ...series) => ({ kind, title: "T", labels, series: series.map((values, i) => ({ name: `S${i + 1}`, values })) });
const draw = (s, width = 600) => layout(normalize(s), { width, fontSize: 14 });
const texts = (lay) => lay.shapes.filter((shape) => shape.t === "text").map((shape) => shape.text);
const bars = (lay) => lay.shapes.filter((shape) => shape.t === "rect" && shape.i !== undefined);
const inside = (lay) => lay.shapes.every((shape) => {
  const xs = shape.t === "rect" ? [shape.x, shape.x + shape.w] : shape.t === "line" ? [shape.x1, shape.x2] : shape.t === "path" ? shape.d.filter(Boolean).map((p) => p[0]) : [shape.x];
  return xs.every((x) => x >= -0.5 && x <= lay.width + 0.5);
});

test("axis steps are round numbers that include zero", () => {
  assert.deepStrictEqual(ticks(0, 57, 5, true).values, [0, 20, 40, 60]);
  assert.deepStrictEqual(ticks(-3.2, 10.1, 5, false).values, [-5, 0, 5, 10, 15]);
  assert.deepStrictEqual(ticks(0, 0.7, 5, false).values, [0, 0.2, 0.4, 0.6, 0.8]);
  assert.deepStrictEqual(ticks(3, 3, 5, true).values, [0, 1, 2, 3]);
  for (const [lo, hi] of [[0, 1], [0, 13], [0, 999], [-50, 7], [0, 219132962], [0, 4.5e12]]) {
    const { values, step } = ticks(lo, hi, 5, false);
    assert.ok(values.includes(0), `${lo}..${hi} has zero`);
    assert.ok(values[0] <= lo && values[values.length - 1] >= hi, `${lo}..${hi} covers the data`);
    const lead = step / 10 ** Math.floor(Math.log10(step));
    assert.ok([1, 2, 2.5, 5, 10].some((n) => Math.abs(n - lead) < 1e-9), `step ${step} is round`);
  }
});

test("counts get whole steps", () => {
  assert.ok(ticks(0, 2, 5, true).values.every(Number.isInteger));
});

test("all zero draws an axis and no empty chart", () => {
  const lay = draw(spec("columns", ["A", "B"], [0, 0]));
  assert.ok(lay.height > 0);
  assert.ok(texts(lay).includes("0"));
});

test("a missing value is missing, never zero", () => {
  const data = normalize(spec("line", ["A", "B", "C"], [1, null, 3]));
  assert.deepStrictEqual(data.series[0].values, [1, null, 3]);
  const path = draw(spec("line", ["A", "B", "C"], [1, null, 3])).shapes.find((shape) => shape.t === "path" && shape.d.length === 3);
  assert.strictEqual(path.d[1], null);
  assert.deepStrictEqual(rows(data)[2], ["B", ""]);
  assert.strictEqual(normalize(spec("bars", ["A", "B"], ["12", NaN]))?.series[0].values[0] ?? null, null, "a word is not a number");
});

test("nothing to draw is null", () => {
  assert.strictEqual(normalize(null), null);
  assert.strictEqual(normalize({ labels: [], series: [] }), null);
  assert.strictEqual(normalize(spec("bars", ["A"], [null])), null);
  assert.strictEqual(normalize({ labels: ["A"], series: "x" }), null);
});

test("negative values go the other side of zero", () => {
  const lay = draw(spec("columns", ["Up", "Down"], [10, -4]));
  const [up, down] = bars(lay);
  const zero = lay.shapes.find((shape) => shape.t === "line" && shape.c === "axis");
  assert.ok(Math.abs(up.y + up.h - zero.y1) < 0.5, "up ends on zero");
  assert.ok(Math.abs(down.y - zero.y1) < 0.5, "down starts on zero");
  const h = draw(spec("bars", ["Up", "Down"], [10, -4]));
  const [right, left] = bars(h);
  assert.ok(left.x + left.w <= right.x + 0.5);
  assert.ok(texts(h).includes("−4"));
});

test("one value and all the same", () => {
  assert.strictEqual(bars(draw(spec("bars", ["Only"], [5]))).length, 1);
  const same = bars(draw(spec("columns", ["A", "B", "C"], [7, 7, 7])));
  assert.ok(same.every((bar) => Math.abs(bar.h - same[0].h) < 0.01 && bar.h > 10));
});

test("very large amounts read short on the axis and whole in the table", () => {
  assert.strictEqual(formatValue(219132962, "currency", true), "$219M");
  assert.strictEqual(formatValue(4.5e12, "currency", true), "$4500B");
  assert.strictEqual(formatValue(219132962, "currency"), "$219,132,962");
  assert.strictEqual(formatValue(-1234, "currency"), "−$1,234");
  assert.strictEqual(formatValue(12.345, "number"), "12.35");
  const lay = draw({ ...spec("columns", ["FY 2025-26", "FY 2026-27"], [219132962, 231000000]), format: "currency" });
  assert.ok(texts(lay).some((t) => t.endsWith("M")));
  assert.ok(inside(lay));
});

test("57 labels: every bar drawn, nothing outside, labels never overlap", () => {
  const labels = Array.from({ length: 57 }, (_, i) => `Department number ${i + 1}`);
  const values = labels.map((_, i) => (i + 1) * 1000);
  const columns = draw(spec("columns", labels, values), 600);
  assert.strictEqual(bars(columns).length, 57);
  assert.ok(inside(columns));
  const under = columns.shapes.filter((shape) => shape.t === "text" && shape.c === "muted" && shape.a !== "end");
  const lineOf = new Map();
  under.forEach((shape) => lineOf.set(shape.y, [...(lineOf.get(shape.y) || []), shape]));
  lineOf.forEach((line) => line.sort((a, b) => a.x - b.x).forEach((shape, i) => i && assert.ok(shape.x - line[i - 1].x >= 8, "labels apart")));
  // Measured by their words, not their anchors: the first and last are pulled inside the chart, and must not touch.
  const apart = (lay, fs) => {
    const span = (shape) => { const w = shape.text.length * fs * 0.58; const left = shape.a === "start" ? shape.x : shape.a === "end" ? shape.x - w : shape.x - w / 2; return [left, left + w]; };
    const rows = new Map();
    lay.shapes.filter((shape) => shape.t === "text" && shape.c === "muted" && shape.y > lay.height - fs * 4).forEach((shape) => rows.set(shape.y, [...(rows.get(shape.y) || []), span(shape)]));
    return [...rows.values()].every((row) => row.sort((a, b) => a[0] - b[0]).every((one, i) => !i || one[0] >= row[i - 1][1]));
  };
  assert.ok(apart(columns, 14), "labels never overlap");
  const budget = Array.from({ length: 57 }, (_, i) => `Budget unit ${i + 1}`);
  const tight = layout(normalize(spec("columns", budget, budget.map((_, i) => i + 1))), { width: 190, fontSize: 28 });
  assert.ok(apart(tight, 28) && inside(tight), "320 px at 200% text: still apart");
  const horizontal = draw(spec("bars", labels, values), 600);
  assert.strictEqual(bars(horizontal).length, 57);
  assert.ok(texts(horizontal).filter((t) => t.startsWith("Department")).length >= 57);
});

test("long names wrap and are never cut off", () => {
  const name = "Health and Human Services Behavioral Health and Recovery Services Administration";
  const lay = draw(spec("bars", [name, "Short"], [5, 3]), 320);
  assert.strictEqual(texts(lay).filter((t) => name.includes(t)).join(" "), name);
  assert.ok(inside(lay));
  assert.deepStrictEqual(wrap("Supercalifragilistic word", 20, (t) => t.length * 8), ["Supercalifragilistic", "word"]);
  assert.deepStrictEqual(wrap("Lagunitas-Forest Knolls", 80, (t) => t.length * 8), ["Lagunitas-", "Forest", "Knolls"], "a long word breaks after its hyphen");
  assert.deepStrictEqual(wrap("Lagunitas-Forest", 200, (t) => t.length * 8), ["Lagunitas-Forest"], "a word that fits keeps its hyphen in place");
});

test("at 320 px with 200% text, the unit wraps and the axis numbers never touch", () => {
  const unit = "People per household, ± 90% margin of error";
  const lay = layout(normalize({ ...spec("bars", ["Lagunitas-Forest Knolls", "Novato"], [2.61, 2.58]), unit }), { width: 225, fontSize: 32 });
  const measure = (t) => String(t).length * 32 * 0.58;
  const words = lay.shapes.filter((shape) => shape.t === "text");
  assert.ok(words.every((one) => one.a !== "middle" || (one.x - measure(one.text) / 2 >= -0.5 && one.x + measure(one.text) / 2 <= lay.width + 0.5)), "centered words stay inside");
  assert.strictEqual(texts(lay).filter((t) => /[a-z]/.test(t) && unit.includes(t)).join(" "), unit, "every word of the unit is drawn");
  const numbers = words.filter((shape) => /^\d+$/.test(shape.text) && shape.a === "middle");
  numbers.slice(1).forEach((one, i) => assert.ok(one.x - measure(one.text) / 2 > numbers[i].x + measure(numbers[i].text) / 2, `${numbers[i].text} and ${one.text} do not touch`));
});

test("several series are named directly, side by side, dashes on lines", () => {
  const lay = draw(spec("columns", ["A", "B"], [1, 2], [3, 4], [5, 6]));
  assert.ok(["S1", "S2", "S3"].every((name) => texts(lay).filter((t) => t === name).length === 2), "a legend and the first group's columns name every series");
  assert.strictEqual(bars(lay).length, 6);
  const named = lay.shapes.filter((shape) => shape.t === "text" && shape.text === "S2" && shape.c === "text").pop();
  const second = bars(lay).find((bar) => bar.s === 1 && bar.i === 0);
  assert.ok(Math.abs(named.x - (second.x + second.w / 2)) < 2, "a name sits under its column");
  const line = draw(spec("line", ["A", "B", "C"], [1, 2, 9], [3, 4, 2]));
  const dashes = line.shapes.filter((shape) => shape.t === "path" && shape.w === 2.5).map((shape) => shape.dash);
  assert.strictEqual(new Set(dashes).size, 2, "each line has its own dash");
  const ends = line.shapes.filter((shape) => shape.t === "text" && ["S1", "S2"].includes(shape.text));
  assert.strictEqual(ends.length, 2, "each line is named once, at its end, with no legend");
  assert.ok(ends[0].y < ends[1].y, "the higher line's name is higher");
  assert.ok(inside(line));
  const horizontal = draw(spec("bars", ["A", "B"], [1, 2], [3, 4]));
  assert.ok(texts(horizontal).includes("S1: 1") && texts(horizontal).includes("S2: 3") && texts(horizontal).includes("4"), "the first row of bars names its series");
  const narrow = layout(normalize({ ...spec("line", ["A", "B"], [1, 2], [3, 4]), series: [{ name: "A very long series name indeed", values: [1, 2] }, { name: "Another long series name", values: [3, 4] }] }), { width: 300, fontSize: 14 });
  assert.ok(narrow.shapes.some((shape) => shape.t === "text" && shape.text.startsWith("A very")) && inside(narrow), "no room at the end: a legend instead");
});

test("no texture fills: every bar is one solid series color", () => {
  const lay = draw(spec("columns", ["A", "B"], [1, 2], [3, 4]));
  assert.ok(bars(lay).every((bar) => Object.keys(bar).every((key) => ["t", "x", "y", "w", "h", "s", "i"].includes(key))));
});

test("margins of error and value labels (Census)", () => {
  const s = spec("bars", ["A", "B"], [10, 20]);
  s.series[0].margins = [2, 3];
  s.series[0].texts = ["10.0%", "20.0%"];
  const lay = draw(s);
  assert.ok(texts(lay).includes("10.0%"));
  assert.strictEqual(lay.shapes.filter((shape) => shape.t === "line" && shape.c === "text").length, 6, "a line and two caps for each");
  assert.ok(ticks(0, 23, 5, true).max >= 23);
});

test("more than the limit: the first ones, and says so", () => {
  const labels = Array.from({ length: 150 }, (_, i) => `L${i}`);
  const data = normalize(spec("bars", labels, labels.map(() => 1)));
  assert.strictEqual(data.shown, 100);
  assert.strictEqual(data.total, 150);
  assert.strictEqual(normalize(spec("columns", labels, labels.map(() => 1), labels.map(() => 2))).shown, 50);
  assert.strictEqual(normalize(spec("line", Array(900).fill("d"), Array(900).fill(1))).shown, 800);
});

test("the summary states the result", () => {
  assert.strictEqual(normalize(spec("bars", ["Marin IJ", "Light"], [120, 85])).summary, "Largest: Marin IJ at 120, of 2 shown.");
  assert.strictEqual(normalize(spec("line", ["Dec 1", "Dec 2"], [3, 9])).summary, "12 total, peaking at 9 on Dec 2.");
  assert.strictEqual(normalize({ ...spec("bars", ["A"], [1]), summary: "Written by hand." }).summary, "Largest: A at 1, of 1 shown.", "the sentence is always made from the numbers");
  assert.strictEqual(normalize(spec("columns", ["A", "B"], [1, 2], [3, null])).summary, "S1 totals 3; S2 totals 3.");
  const pct = spec("bars", ["San Rafael", "Novato"], [52.4, 61.2]);
  pct.series[0].texts = ["52.4%", "61.2%"];
  assert.strictEqual(summarize(normalize(pct)), "Largest: Novato at 61.2%, of 2 shown.", "a value's own words are used");
  assert.strictEqual(normalize({ ...spec("bars", ["A"], [219132962]), format: "currency" }).summary, "Largest: A at $219,132,962, of 1 shown.", "whole amounts, not short ones");
});

test("rows hold the data as written, for CSV and JSON", () => {
  const s = spec("columns", ["A", "B"], [1.5, 2]);
  s.axis = "Year";
  assert.deepStrictEqual(rows(normalize(s)), [["Year", "S1"], ["A", "1.5"], ["B", "2"]]);
});

test("labels and words are text, never markup", () => {
  const lay = draw(spec("bars", ["<img src=x onerror=alert(1)>"], [1]));
  assert.ok(texts(lay).join(" ").includes("<img"), "kept as words, drawn with textContent");
});

test("narrow (320 px at 200% text): bars put names above, nothing outside", () => {
  const lay = layout(normalize(spec("bars", ["Public Safety", "Health and Human Services"], [219132962, 180000000])), { width: 280, fontSize: 28 });
  assert.ok(inside(lay));
  const line = layout(normalize(spec("line", Array.from({ length: 30 }, (_, i) => `Dec ${i + 1}`), Array.from({ length: 30 }, (_, i) => i))), { width: 280, fontSize: 28 });
  assert.ok(inside(line));
  const tall = layout(normalize({ ...spec("columns", ["A", "B", "C"], [17890809, 4911771, -120000]), format: "currency" }), { width: 190, fontSize: 28 });
  const axis = tall.shapes.filter((shape) => shape.t === "text" && shape.a === "end" && shape.c === "muted").map((shape) => shape.y).sort((a, b) => a - b);
  axis.forEach((y, i) => i && assert.ok(y - axis[i - 1] >= 28 * 1.3, `axis numbers apart at 200% text: ${axis}`));
});

test("the readout says where it is and, on a line, the change from the label before", () => {
  const line = normalize(spec("line", ["Nov 1", "Nov 2", "Nov 3", "Nov 4"], [10, 14, 14, null], [5, 3, null, 2]));
  assert.deepStrictEqual(describe(line, 0), { label: "Nov 1", position: "1 of 4", lines: ["S1: 10", "S2: 5"] });
  assert.deepStrictEqual(describe(line, 1).lines, ["S1: 14, up 4 from Nov 1", "S2: 3, down 2 from Nov 1"]);
  assert.deepStrictEqual(describe(line, 2).lines, ["S1: 14, same as Nov 2", "S2: No data"]);
  assert.deepStrictEqual(describe(line, 3).lines, ["S1: No data", "S2: 2"], "no change without both values");
  const money = normalize({ ...spec("line", ["FY 1", "FY 2"], [1000000, 1250000.5]), format: "currency" });
  assert.deepStrictEqual(describe(money, 1).lines, ["$1,250,001, up $250,001 from FY 1"]);
  const columns = normalize(spec("columns", ["A", "B"], [1, 2]));
  assert.deepStrictEqual(describe(columns, 1), { label: "B", position: "2 of 2", lines: ["2"] }, "columns: position, no change");
});

test("the unit is shown on the value axis", () => {
  const unit = "Mentions per day";
  for (const kind of ["line", "columns", "bars"]) {
    const lay = draw({ ...spec(kind, ["A", "B"], [1, 2]), unit });
    assert.ok(texts(lay).includes(unit), `${kind} shows its unit`);
    assert.ok(inside(lay));
  }
  assert.ok(!texts(draw(spec("bars", ["A"], [1]))).includes(""), "no empty unit");
  assert.strictEqual(normalize({ ...spec("bars", ["A"], [1]), table: false }).table, false);
  assert.strictEqual(normalize(spec("bars", ["A"], [1])).table, true);
});

test("at 320 px with 200% text, a series name too wide for the legend wraps inside the chart", () => {
  const fs = 32;
  const measure = (text) => String(text).length * fs * 0.62; // a wide font, such as Verdana
  const s = { kind: "columns", title: "T", labels: ["Salaries and Benefits", "Services"], series: ["FY 2024-25", "FY 2025-26"].map((name, i) => ({ name, values: [16 + i, 4 + i] })) };
  const lay = layout(normalize(s), { width: 190, fontSize: fs, measure });
  const words = lay.shapes.filter((shape) => shape.t === "text" && shape.a === "start");
  assert.ok(words.every((one) => one.x + measure(one.text) <= lay.width + 0.5), `every legend word ends inside the chart: ${words.map((one) => one.text)}`);
  assert.ok(texts(lay).includes("FY") && texts(lay).includes("2024-25"), "the name wraps, and no word is cut");
  const keys = lay.shapes.filter((shape) => shape.t === "rect" && shape.i === undefined);
  assert.ok(keys[1].y > keys[0].y + fs, "the next name starts below the wrapped one");
});

test("a name under the chart that reaches into the axis numbers sits below the lowest of them", () => {
  const fs = 32;
  const measure = (text) => String(text).length * fs * 0.62;
  const lay = layout(normalize(spec("columns", ["Salaries and Benefits", "Services"], [16, -2])), { width: 190, fontSize: fs, measure });
  const lowest = lay.shapes.filter((shape) => shape.t === "text" && shape.a === "end").sort((a, b) => b.y - a.y)[0];
  const name = lay.shapes.find((shape) => shape.t === "text" && shape.text === "Salaries");
  assert.ok(name.y - fs * 0.75 >= lowest.y + fs * 0.25, `"Salaries" (top ${name.y - fs * 0.75}) clears "${lowest.text}" (bottom ${lowest.y + fs * 0.25})`);
});
