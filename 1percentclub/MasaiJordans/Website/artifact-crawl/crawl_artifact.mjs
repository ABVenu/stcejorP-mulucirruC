import { chromium } from "playwright";
import { writeFileSync } from "fs";
import { dirname, join } from "path";
import { fileURLToPath } from "url";

const out = dirname(fileURLToPath(import.meta.url));
const url = "https://claude.ai/artifact/KqQN9ZDBsJRPFX5SDPxSv8";

const browser = await chromium.launch({
  channel: "chrome",
  headless: false,
  args: [
    "--disable-blink-features=AutomationControlled",
    "--disable-infobars",
  ],
});

const context = await browser.newContext({
  viewport: { width: 1440, height: 900 },
  userAgent:
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
  locale: "en-US",
});

await context.addInitScript(() => {
  Object.defineProperty(navigator, "webdriver", { get: () => undefined });
});

const page = await context.newPage();
page.setDefaultTimeout(60000);

console.log("GOTO", url);
await page.goto(url, { waitUntil: "domcontentloaded", timeout: 60000 });

for (let i = 0; i < 8; i++) {
  await page.waitForTimeout(2500);
  const title = await page.title();
  const body = (await page.locator("body").innerText().catch(() => "")).slice(0, 400);
  console.log(`T${i}`, title, JSON.stringify(body).slice(0, 220));
  await page.screenshot({
    path: join(out, `02-wait-${i}.png`),
    fullPage: true,
  });
  if (
    /scout|climb|peak|jordan|invite|masai/i.test(body) &&
    !/verify you are human|security verification/i.test(body)
  ) {
    break;
  }
}

const text = await page.locator("body").innerText();
writeFileSync(join(out, "artifact-text.txt"), text, "utf8");
await page.screenshot({ path: join(out, "03-final-full.png"), fullPage: true });

const frames = page.frames();
const frameNotes = [];
for (const f of frames) {
  const t = await f.locator("body").innerText().catch(() => "");
  frameNotes.push(`FRAME ${f.url()}\n${t.slice(0, 2000)}\n`);
}
writeFileSync(join(out, "frames-text.txt"), frameNotes.join("\n---\n"), "utf8");

console.log("DONE chars", text.length);
await browser.close();
