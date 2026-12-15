// The examples on charts.html that app code draws with marinChart. The others are [data-chart] in the page.
const days = Array.from({ length: 30 }, (_, i) => new Date(Date.UTC(2026, 10, i + 1)).toLocaleDateString("en-US", { month: "short", day: "numeric", timeZone: "UTC" }));
const wave = (base, size, shift) => days.map((_, i) => Math.max(0, Math.round(base + size * Math.sin((i + shift) / 3) + (i % 7 === 5 ? 6 : 0))));

const examples = {
  "line-two": {
    title: "Mentions over time",
    kind: "line",
    axis: "Day",
    labels: days,
    series: [{ name: "News", values: wave(14, 6, 0) }, { name: "Social", values: wave(9, 5, 2) }],
  },
  "line-gap": {
    title: "Visits, with days missing",
    kind: "line",
    axis: "Day",
    labels: days.slice(0, 14),
    series: [{ name: "Visits", values: [42, 51, 47, null, null, 38, 60, 72, 65, null, 58, 61, 70, 66] }],
  },
  margins: {
    title: "Homes owned, with margins of error",
    kind: "bars",
    axis: "Place",
    labels: ["San Rafael", "Novato", "Mill Valley", "Sausalito"],
    series: [{ name: "Owners", values: [52.4, 61.2, 70.8, 44.1], margins: [2.1, 2.6, 3.4, 5.2], texts: ["52.4%", "61.2%", "70.8%", "44.1%"] }],
    summary: "Mill Valley has the most homes owned, 70.8%.",
  },
  many: {
    title: "Budget units, 57 columns",
    kind: "columns",
    axis: "Budget unit",
    format: "currency",
    labels: Array.from({ length: 57 }, (_, i) => `Budget unit ${i + 1}`),
    series: [{ name: "FY 2026-27", values: Array.from({ length: 57 }, (_, i) => Math.round(1200000 + 900000 * Math.sin(i / 4) + i * 40000)) }],
  },
};

document.querySelectorAll("[data-example]").forEach((element) => {
  marinChart(element, examples[element.dataset.example]);
});
