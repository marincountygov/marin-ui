// Tests of shared/card.js.  Run: node --test tests/card.test.js
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const { marinCard, marinCards } = require("../shared/card.js");

const THING = { id: "0012", name: "Accountant I", href: "?job=0012" };
const has = (html, text) => assert.ok(html.includes(text), `${text} in ${html}`);
const not = (html, text) => assert.ok(!html.includes(text), `no ${text} in ${html}`);

test("a name alone is a link and Share, with nothing to copy", () => {
  const html = marinCard(THING);
  has(html, '<h3 class="app-card__title"><a href="?job=0012">Accountant I</a></h3>');
  has(html, 'actions="share"');
  ["app-card__text", "app-card__figures", "app-card__detail", "app-status", "app-card__icon", "app-card__select", "<select"].forEach((part) => not(html, part));
});

test("a description replaces figures, and there are at most two figures", () => {
  not(marinCard({ ...THING, text: "Text", figures: [["A", "1"]] }), "app-card__figures");
  assert.equal(marinCard({ ...THING, figures: [["A", "1"], ["B", "2"], ["C", "3"]] }).match(/<dt>/g).length, 2);
});

test("buttons show only when they have something to act on, in one order", () => {
  has(marinCard({ ...THING, text: "Text", file: "a.pdf" }, { compare: true }), 'actions="compare copy download share"');
  not(marinCard({ ...THING, text: "Text" }, { actions: false }), "marin-actions");
  // Copy needs a description: figures or a small line alone are not worth a button.
  has(marinCard({ ...THING, detail: "Class code 0012", figures: [["Pay", "$1"]] }), 'actions="share"');
});

test("text is never read as HTML, and only web and app addresses are links", () => {
  const html = marinCard({ id: '"><i>', name: "<b>x</b>", href: "javascript:alert(1)", text: "<script>" });
  ["<b>", "<i>", "<script>", "javascript:", "<a "].forEach((part) => not(html, part));
  not(marinCard({ ...THING, icon: { lucide: "x", markup: '<path d="M0 0" onload="x"/><script>' } }, { icon: true }), "svg");
});

test("icons show for a mix of kinds, for all the cards or none", () => {
  const place = { ...THING, id: "1", kind: "place" };
  const person = { ...THING, id: "2", kind: "person" };
  assert.equal(marinCards([place, person]).match(/<svg/g).length, 2);
  not(marinCards([place, place]), "<svg");
  not(marinCards([place, person, { ...THING, kind: undefined }]), "<svg");
  has(marinCards([place], { icons: true }), "<svg");
  not(marinCards([place, person], { icons: false }), "<svg");
});

test("an icon keeps the grid it is drawn on, and a logo has no words of its own", () => {
  has(marinCard({ ...THING, icon: { markup: '<circle cx="24" cy="27" r="14"/>', viewBox: "0 0 48 48" } }, { icon: true }), '<svg viewBox="0 0 48 48"><circle');
  has(marinCard({ ...THING, icon: { markup: '<path d="M0 0"/>', viewBox: '"><b>' } }, { icon: true }), '<svg viewBox="0 0 24 24">');
  has(marinCard({ ...THING, image: "logos/a.svg" }), '<img class="app-card__image" src="logos/a.svg" alt="" loading="lazy">');
  not(marinCard({ ...THING, image: "javascript:x" }), "<img");
});

test("Compare needs two things", () => {
  not(marinCards([THING], { compare: true }), "compare");
  has(marinCards([THING, { ...THING, id: "2" }], { compare: true }), "compare");
});

test("a kind's icon is the stock Lucide icon", () => {
  const icons = { document: "file-text", event: "calendar", organization: "building-2", person: "user-round", place: "map-pin", program: "layers" };
  Object.entries(icons).forEach(([kind, lucide]) => {
    const svg = fs.readFileSync(path.join(__dirname, `../vendor/icons/lucide/${lucide}.svg`), "utf8");
    const shapes = svg.replace(/\s+/g, " ").match(/<svg[^>]*>(.*)<\/svg>/)[1].trim().replace(/\s*\/>/g, "/>").replace(/>\s+</g, "><");
    has(marinCard({ ...THING, kind }, { icon: true }), shapes);
  });
});

test("a card carries what its list is sorted by", () => {
  has(marinCard({ ...THING, sort: { name: "Accountant I", value: 9 } }), ' data-sort-name="Accountant I" data-sort-value="9">');
});
