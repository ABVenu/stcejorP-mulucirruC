import { chromium } from "playwright";
import { writeFileSync } from "fs";
import { dirname, join } from "path";
import { fileURLToPath } from "url";

const out = dirname(fileURLToPath(import.meta.url));
const url = "https://claude.ai/artifact/KqQN9ZDBsJRPFX5SDPxSv8";

const browser = await chromium.launch({
  channel: "chrome",
  headless: false,
  args: ["--disable-blink-features=AutomationControlled"],
});
const context = await browser.newContext({
  viewport: { width: 1440, height: 900 },
  userAgent:
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
});
await context.addInitScript(() => {
  Object.defineProperty(navigator, "webdriver", { get: () => undefined });
});
const page = await context.newPage();
await page.goto(url, { waitUntil: "domcontentloaded", timeout: 60000 });
await page.waitForTimeout(4000);

const frame = page.frames().find((f) => f.url().includes("claudeusercontent.com"));
if (!frame) {
  console.log("NO FRAME");
  await browser.close();
  process.exit(1);
}

const frameEl = page.frameLocator('iframe[src*="claudeusercontent"]');

const dumps = [];
for (let i = 0; i < 18; i++) {
  const text = await frame.locator("body").innerText();
  dumps.push(`\n===== SCROLL ${i} =====\n${text}`);
  await page.screenshot({
    path: join(out, `scroll-${String(i).padStart(2, "0")}.png`),
  });
  await frame.evaluate(() => window.scrollBy(0, 850));
  await page.mouse.wheel(0, 900);
  await page.waitForTimeout(700);
}

writeFileSync(join(out, "artifact-full-text.txt"), dumps.join("\n"), "utf8");
const finalText = await frame.locator("body").innerText();
writeFileSync(join(out, "artifact-last-view.txt"), finalText, "utf8");

const headings = await frame.evaluate(() => {
  const nodes = [...document.querySelectorAll("h1,h2,h3,h4,nav,button,[class]")];
  const interesting = [];
  const seen = new Set();
  for (const el of document.querySelectorAll("*")) {
    const t = (el.childNodes.length && [...el.childNodes].every((n) => n.nodeType === 3)
      ? el.textContent
      : "")
      .trim();
    if (t && t.length < 80 && !seen.has(t)) {
      seen.add(t);
      interesting.push(t);
    }
  }
  return interesting.slice(0, 250);
});
writeFileSync(join(out, "artifact-short-strings.txt"), headings.join("\n"), "utf8");

console.log("last view chars", finalText.length);
console.log("short strings", headings.length);
await browser.close();
