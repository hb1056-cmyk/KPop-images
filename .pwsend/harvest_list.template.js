// List-layout Drive folder harvest. Tall viewport, one pass, keyed by id.
// Usage: set globalThis.__URL via a wrapper, or edit URL below. Returns every
// row as {id,name,text} plus duplicate-name and owner summaries.
async (page) => {
  const URL = 'https://drive.google.com/drive/u/1/folders/__FOLDER_ID__';
  const EXPECTED = __EXPECTED__;  // names from bin/upload_list.py, a fresh directory walk
  const EXPECT_TITLE = __TITLE__;  // manifest video_title; must appear on the folder page
  await page.setViewportSize({ width: 1500, height: 900 });
  await page.goto(URL);
  await page.waitForTimeout(5000);
  // Owner/size/modified columns exist ONLY in list layout.
  await page.evaluate(() => { const r = document.querySelector('[role="radiogroup"] [role="radio"][aria-label="List"]'); if (r && r.getAttribute('aria-checked') !== 'true') r.click(); });
  await page.waitForTimeout(2500);
  await page.setViewportSize({ width: 1500, height: 9000 });
  await page.waitForTimeout(4000);
  const label = await page.evaluate(() => [...document.querySelectorAll('[aria-label*="Google Account"]')].map(e => e.getAttribute('aria-label')));
  const rows = await page.evaluate(() => {
    const byId = {};
    document.querySelectorAll('c-wiz div[data-id]').forEach(e => {
      const id = e.getAttribute('data-id');
      if (!/^[A-Za-z0-9_-]{20,60}$/.test(id)) return;
      const tr = e.closest('tr') || e;
      const t = (tr.innerText || '').replace(/\s+/g, ' ').trim();
      if (!byId[id] || t.length > byId[id].length) byId[id] = t;
    });
    return Object.entries(byId).map(([id, text]) => {
      const m = text.match(/^(.*?\.(?:png|mp3|md|txt|json))\b/i);
      return { id, name: m ? m[1] : null, text: text.slice(0, 200) };
    });
  });
  const cnt = {};
  rows.forEach(r => cnt[r.name] = (cnt[r.name] || 0) + 1);
  const names = rows.map(r => r.name).filter(Boolean);
  const missing = EXPECTED.filter(n => !names.includes(n));
  const extra = names.filter(n => !EXPECTED.includes(n));
  const dupNames = Object.entries(cnt).filter(e => e[1] > 1 && e[0] !== 'null').map(e => e[0]);
  const pageText = await page.evaluate(() => document.body.innerText);
  const titleOnPage = pageText.includes(EXPECT_TITLE);
  const notMeCount = rows.filter(r => !/^\S+ (Shared )?me /.test(r.text)).length;
  const verdict = (missing.length === 0 && extra.length === 0 && dupNames.length === 0 &&
                   rows.length === EXPECTED.length && titleOnPage && notMeCount === 0) ? 'PASS' : 'FAIL';
  return { verdict, expected: EXPECTED.length, found: rows.length, missing, extra, dupNames,
           titleOnPage, notMeCount, url: page.url(), label, n: rows.length,
           dups: Object.entries(cnt).filter(e => e[1] > 1 || !e[0]),
           names: rows.map(r => r.name).filter(Boolean).sort(),
           detail: rows.filter(r => /manifest|narration|02-01|^00-00/.test(r.text)),
           ownerMe: rows.filter(r => /^\S+ (Shared )?me /.test(r.text)).length,
           notMe: rows.filter(r => !/^\S+ (Shared )?me /.test(r.text)).map(r => r.text) };
}
