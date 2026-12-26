// ONE FRAME per tool call, for twice-still-sells-out-stadiums (KP-114), style-3.
//
// Served by the bridge at /driver so the Playwright call is a four-line shim:
// the tool echoes whatever code it is given back into the transcript on every
// call, and a 90-frame set would otherwise be 90 copies of this file.
//
// WHAT THIS HAS TO SURVIVE (all observed on 2026-11-22):
//
//  * A fresh thread REFUSES the first image request, offering SVG instead.
//    The recovery is a RESUBMIT, not a new send: click Edit on the refused
//    turn, append one space, click Update. The channel owner found this by
//    hand and reports it sometimes needs doing MORE THAN ONCE, so it retries.
//
//  * "I seem to be encountering an error" is a second, different failure and
//    takes the same recovery.
//
//  * THE LAST TURN'S IMAGE IS NOT NECESSARILY A NEW IMAGE. After an Update the
//    conversation re-renders, and a scraper that takes turns[last] can capture
//    a picture that was already in the thread. That shipped beat 3's drawing
//    under beat 2's name. So every image already present is recorded FIRST, by
//    src, and only an image whose src is not in that set is accepted.
//
//  * Text selectors lie. Menu rows' textContent carries whitespace, and
//    hasText:'Image' matches the "Images" tool chip and switches the image
//    tool OFF. Everything here matches on aria-label or walks the DOM.
async (page) => {
  const oneFrame = async (page) => {
    const B = 'http://127.0.0.1:8731';
    const SHA = '40b2afb1e856fdd1';
    const COUNT = 71;
    globalThis.__IN_THREAD = globalThis.__IN_THREAD || 0;
    const PER_THREAD = globalThis.__PER_THREAD || 10;
    let THREAD = globalThis.__THREAD || 'new';
    if (globalThis.__IN_THREAD >= PER_THREAD) { THREAD = 'new'; globalThis.__IN_THREAD = 0; }
    const U = globalThis.__U || '0';
    const log = [];

    const who = await (await page.request.get(B + '/whoami')).json();
    if (who.sha256 !== SHA || who.count !== COUNT) return { ABORT: 'WRONG PROMPT SET', who };

    // DO NOT RE-SERVE A FRAME THAT JUST FAILED. /next returns the first
    // UNSAVED frame, so a loop of three passes spent all three on the same
    // image - with the inner recovery that was up to nine attempts on one
    // frame, and it looked like a stuck loop from outside.
    globalThis.__SKIP = globalThis.__SKIP || [];
    const want = globalThis.__FILE;
    let it;
    if (want) {
      it = await (await page.request.get(B + '/one?file=' + want)).json();
    } else {
      const todo = await (await page.request.get(B + '/next?count=12')).json();
      it = todo.find(x => !globalThis.__SKIP.includes(x.file));
      if (!it) {
        const st = await (await page.request.get(B + '/state')).json();
        return { done: true, note: 'nothing left unskipped', skipped: globalThis.__SKIP,
                 saved_total: st.saved };
      }
    }

    // One-off prompt variant for a frame the model keeps refusing (set per call).
    if (globalThis.__FULL) it.prompt = globalThis.__FULL;
    if (globalThis.__REPL) for (const [x, y] of (Array.isArray(globalThis.__REPL[0]) ? globalThis.__REPL : [globalThis.__REPL])) it.prompt = it.prompt.split(x).join(y);

    if (THREAD === 'new') {
      // A fresh thread needs the tool ON and BOTH selectors set. Neither has a
      // default, and a send with them unset is what errors.
      await page.goto(`https://gemini.google.com/u/${U}/app`);
      await page.waitForTimeout(4000);
      await page.locator('button[aria-label="Upload & tools"]').click();
      await page.waitForTimeout(1400);
      const ci = page.locator('[role="menuitemcheckbox"]').filter({ hasText: 'Create image' }).first();
      if ((await ci.getAttribute('aria-checked')) !== 'true') { await ci.click(); await page.waitForTimeout(2200); }
      else { await page.keyboard.press('Escape').catch(() => {}); }
      await page.waitForTimeout(800);
      // 2026-12-12 UI: ticking Create image now navigates to a dedicated
      // /u/N/image surface, and the Aspect ratio / Format buttons exist in the
      // DOM but are HIDDEN until the composer has focus and some text in it.
      // Type one throwaway character to reveal them; the main flow below
      // clears the composer (Ctrl+A, Backspace) before inserting the prompt.
      {
        const cmp = page.locator("div[aria-label='Enter a prompt for Gemini']").first();
        await cmp.click();
        await page.keyboard.insertText('x');
        await page.waitForTimeout(900);
      }
      // Each entry: [button label prefix, the exact full aria-label once set,
      // the option's own aria-label in the opened menu]. "Count" was added to
      // the composer after Aspect ratio/Format existed and uses a different
      // value format ("1 image", not a bare "1"), so the full target
      // aria-label is given directly per control rather than built from one
      // shared pattern.
      for (const [label, fullLabel, optLabel] of [
        ['Aspect ratio', 'Aspect ratio, 16:9', '16:9'],
        ['Format', 'Format, Image', 'Image'],
        ['Count', 'Count, 1 image', '1 image'],
      ]) {
        const set = await page.evaluate((fl) => !!document.querySelector(`button[aria-label="${fl}"]`), fullLabel);
        if (set) continue;
        // 2026-12-21 UI: the unset Aspect ratio button is icon-only (aria-label
        // "Aspect ratio", no text), so match aria-label first, text second.
        let btn = page.locator(`button[aria-label^="${label}"]`).first();
        if (!(await btn.count())) btn = page.locator('button').filter({ hasText: label }).first();
        // The Count control no longer exists on the /image surface (2026-12-12).
        if (!(await btn.count())) { if (label === 'Count' || (label === 'Format' && globalThis.__NOFORMAT)) continue; return { ABORT: 'NO CONTROL ' + label }; }
        await btn.click();
        await page.waitForTimeout(1400);
        const opt = page.locator(`[role="menuitemradio"][aria-label="${optLabel}"]`).first();
        if (!(await opt.count())) { await page.keyboard.press('Escape').catch(() => {}); return { ABORT: 'NO OPTION ' + optLabel }; }
        await opt.click();
        await page.waitForTimeout(1600);
      }
      // 2026-12-04: switched to leaving the model on Auto rather than forcing
      // Hydrogen High - the user observed Auto performing better on this
      // style-5 set (fewer "image generation not available" refusals), and a
      // fresh thread's model picker defaults to Auto on its own, so this step
      // is now a no-op by design rather than removed outright, in case a
      // later account/session defaults somewhere else.
      globalThis.__THREAD = 'new';   // resolved to a real id after the first send
    } else if (!page.url().includes(THREAD)) {
      await page.goto(`https://gemini.google.com/u/${U}/app/${THREAD}`);
      await page.waitForTimeout(4000);
      if (!page.url().includes(THREAD)) return { ABORT: 'NOT IN THE PRIMED THREAD', url: page.url() };
    }

    const controls = await page.evaluate(() => ({
      ratio: !!document.querySelector('button[aria-label="Aspect ratio, 16:9"]'),
      format: !!document.querySelector('button[aria-label="Format, Image"]'),
      count: !!document.querySelector('button[aria-label="Count, 1 image"]'),
    }));
    if (!controls.ratio || (!controls.format && !globalThis.__NOFORMAT)) return { ABORT: 'RATIO/FORMAT NOT SET', controls };

    // Pinned to Auto, not Hydrogen High, per the user's direct observation
    // on 2026-12-04 that Auto was producing fewer refusals on this style-5
    // set. Still asserted explicitly rather than left unchecked, same as
    // every other pinned control here - a silent drift to some THIRD model
    // should fail loud, not generate quietly under the wrong one.
    const MODEL = globalThis.__MODEL || 'Auto';
    const seenModel = await page.locator("[data-test-id='bard-mode-menu-button']").first()
                        .getAttribute('aria-label').catch(() => '');
    if (!(seenModel || '').includes(MODEL)) {
      return { ABORT: 'WRONG MODEL', wanted: MODEL, saw: seenModel };
    }

    // Every image already in the thread, by src. Anything in here is OLD.
    const seen = async () => await page.evaluate(() =>
      [...document.querySelectorAll('model-response img')]
        .filter(i => i.naturalWidth > 200)
        .map(i => i.currentSrc));
    const known = new Set(await seen());
    log.push(['pre-existing images', known.size]);

    const grabNew = async () => await page.evaluate((knownArr) => {
      const k = new Set(knownArr);
      const imgs = [...document.querySelectorAll('model-response img')]
        .filter(i => i.naturalWidth > 200 && i.complete && i.currentSrc.startsWith('blob:'))
        .filter(i => !k.has(i.currentSrc));
      if (!imgs.length) return null;
      const img = imgs[imgs.length - 1];
      const c = document.createElement('canvas');
      c.width = img.naturalWidth; c.height = img.naturalHeight;
      c.getContext('2d').drawImage(img, 0, 0);
      return { w: img.naturalWidth, h: img.naturalHeight, b64: c.toDataURL('image/png').slice(22) };
    }, [...known]);

    const lastText = async () => await page.evaluate(() => {
      const t = document.querySelectorAll('model-response');
      return t.length ? (t[t.length - 1].innerText || '').replace(/\s+/g, ' ').trim().slice(0, 150) : '(none)';
    });
    const inEditMode = async () => await page.evaluate(() =>
      [...document.querySelectorAll('button')]
        .some(b => (b.innerText || '').replace(/\s+/g, ' ').trim() === 'Update'));
    const clickByText = async (label) => await page.evaluate((label) => {
      const b = [...document.querySelectorAll('button')]
        .find(x => (x.innerText || '').replace(/\s+/g, ' ').trim() === label);
      if (b) { b.click(); return true; }
      return false;
    }, label);

    // Never start on top of a half-finished edit.
    if (await inEditMode()) { await clickByText('Cancel'); await page.waitForTimeout(1500); }

    const composer = page.locator("div[aria-label='Enter a prompt for Gemini']").first();
    await composer.click();
    await page.keyboard.press('ControlOrMeta+A');
    await page.keyboard.press('Backspace');
    await page.keyboard.insertText(it.prompt);
    await page.waitForTimeout(900);
    const chk = await page.evaluate(() => {
      const el = document.querySelector("div[aria-label='Enter a prompt for Gemini']");
      const t = el ? el.innerText : '';
      return { len: t.length, tail: t.trim().slice(-16) };
    });
    // A fixed length floor + a hardcoded TAILS whitelist was tuned to style-3's
    // prompts (~4000+ chars, one of two shared closing sentences). style-5 has
    // no shared closing sentence at all - every prompt ends with its own
    // unique scene-specific line - and runs much shorter (~2200-2600 chars),
    // so neither half of the old check means anything here. The server
    // already hands back the exact prompt it expects (`it.prompt`), so compare
    // the pasted length against THAT instead of a guessed constant - works for
    // any style/project without per-project tuning. A few characters of
    // slack for how contenteditable can normalise whitespace on paste.
    const wantLen = it.prompt.length;
    if (chk.len < wantLen - 10) return { ABORT: 'PASTE INCOMPLETE', chk, wantLen, file: it.file };

    const send = page.locator('button[aria-label="Send message"]');
    if (!(await send.count())) return { ABORT: 'NO SEND BUTTON - still in edit mode?', file: it.file };
    await send.first().click();
    log.push(['sent', it.file]);

    // Hydrogen Thinking is SLOW, and the page says so: while it is working the
    // reply reads "Creating your image". Counting fixed ticks gave up on
    // frames that were still rendering, which then landed seconds later and
    // looked like failures. So a tick only counts when the page is IDLE.
    //
    // THE OLD VERSION BURNED THE WHOLE IDLE BUDGET ON AN INSTANT FAILURE. An
    // error ("I seem to be encountering an error") or a cap message is NOT
    // busy, so idleTicks counted up every pass - but the old loop still
    // required 110 of them (5.5 minutes) before giving up and starting
    // recovery, even though the terminal text was visible on the very first
    // check. The user ended up doing the Edit-space-Update recovery by hand
    // three times while this sat there. Fix: recognise the terminal patterns
    // immediately and bail without waiting out the budget; only a GENUINE
    // stall - not busy, no image, no recognisable terminal text - gets a
    // short grace window (for the busy indicator to appear at all) before
    // bailing too.
    const CAP_RE = [/(maximum|reached).{0,40}(image generation|generating images|image generations)/i,
                     /(image generation|generating images).{0,40}(limit|maximum)/i];
    // ONLY the one phrase actually observed on a real failure. The first
    // version of this also matched "try something else" on its own, which is
    // loose enough to be ordinary UI chrome near a SUCCESSFUL image too (this
    // app shows follow-up suggestions after good responses as well as bad
    // ones) - so it was declaring real successes as failures and triggering
    // an unnecessary Edit-Update retry on top of a frame that had already
    // landed. That retry then sometimes genuinely failed, which is worse than
    // doing nothing. Checked against the LAST model-response text only (via
    // lastText(), already scoped to one element), never the whole page body,
    // so a stray sidebar label or suggestion chip elsewhere can't match it.
    // Third wording seen live: "I encountered an error doing what you asked"
    // (past tense) alongside the original "I seem to be encountering an
    // error" (present progressive) - same lesson as the cap-message comment
    // above, match the shape, not one exact sentence.
    const ERROR_RE = /encounter(ed|ing) an error/i;
    // Text-based busy detection is unreliable two ways: "Creating your image"
    // ALSO appears as static welcome-screen chip text on a blank composer
    // with zero turns (false busy), and Hydrogen High cycles through several
    // different stage captions while genuinely still working - "Refining the
    // Doorways", "Defining the Color Palette", and presumably others never
    // seen yet - so matching a fixed list of phrases went false-idle mid
    // generation and triggered a needless Edit-Update retry on a frame that
    // was still cooking normally. The page has one reliable STRUCTURAL
    // signal instead: a "Stop response" button exists if and only if a
    // response is actively being generated, independent of which caption is
    // showing. Use that as the primary signal; keep the caption regex only
    // as a fallback in case that button's aria-label ever changes.
    const busyNow = async () => await page.evaluate(() => {
      if (document.querySelector('button[aria-label="Stop response"]')) return true;
      const t = document.querySelectorAll('model-response');
      const last = t.length ? (t[t.length - 1].innerText || '') : '';
      return /Creating your image|Thinking|Working on it|Refining|Defining/i.test(last);
    });
    // waitForImage returns a STATUS, not just an image-or-null. The old
    // version collapsed "confirmed error/cap/stall" and "ran out of patience
    // while still genuinely busy" into the same null, so the caller always
    // did an Edit-Update "recovery" on both - which means it was INTERRUPTING
    // real, still-in-progress generations on beats 6 and 7, each of which was
    // correctly drawing the right scene the whole time and only failed to
    // land because this code kept restarting it. Distinguishing the two lets
    // the caller just keep waiting on a genuinely busy response instead of
    // touching it.
    const waitForImage = async (maxSeconds) => {
      const maxTicks = Math.ceil(maxSeconds / 3);
      let idleTicks = 0;
      for (let t = 0; t < maxTicks; t++) {
        await page.waitForTimeout(3000);
        const s = await grabNew();
        if (s) return { shot: s };
        if (await busyNow()) { idleTicks = 0; continue; }
        const turnText = await lastText();
        if (CAP_RE.some(r => r.test(turnText))) return { capped: true, text: turnText };
        if (ERROR_RE.test(turnText)) return { errored: true, text: turnText };
        idleTicks++;
        // ~30s of true silence (not busy, no image, no recognised terminal
        // text) before concluding it's genuinely stalled rather than just
        // slow to register as "complete".
        if (idleTicks >= 10) return { stalled: true };
      }
      return { ceilingBusy: await busyNow() };   // ran out of patience, not out of progress
    };

    let wait = await waitForImage(150);
    let shot = wait.shot;

    // Still genuinely working when the ceiling hit: EXTEND rather than
    // interrupt. Up to eight extensions (~16 more minutes, ~18 total) before
    // finally treating it as abnormally slow. Generous on purpose: three
    // separate beats (6, 7, 42) each genuinely finished correctly only after
    // 10-13 real minutes of continuous "Stop response" business, and the
    // first attempt at this budget (4 extensions, ~10.5 min total) still cut
    // beat 42 off while it was busy - raised again rather than guessed a
    // second time. The cost of waiting is a few more minutes; the cost of
    // interrupting a good generation is losing it outright.
    for (let ext = 0; !shot && wait.ceilingBusy && ext < 8; ext++) {
      log.push(['still genuinely busy, extending wait', ext + 1]);
      wait = await waitForImage(120);
      shot = wait.shot;
    }

    // THE RECOVERY: only for a CONFIRMED error, cap, stall, or a ceiling hit
    // that was NOT busy (i.e. the page genuinely sat idle) - never for a
    // response that was still actively generating.
    for (let attempt = 1; attempt <= 3 && !shot; attempt++) {
      if (wait.capped) {
        log.push(['thread image cap reached', 'rotating']);
        globalThis.__IN_THREAD = 999;          // force a new chat next pass
        globalThis.__SKIP = globalThis.__SKIP.filter(f => f !== it.file);
        return { file: it.file, beat: it.n, ok: false, capped: true, log };
      }
      log.push(['recovery ' + attempt,
                 wait.text || (wait.stalled ? 'stalled, no response' : 'gave up waiting, was idle')]);
      const q = page.locator('user-query, [data-test-id="user-query"]').last();
      const edit = q.locator('button[aria-label="Edit"]').first();
      if (!(await edit.count())) { log.push(['no edit button']); break; }
      let enabled = false;
      for (let w = 0; w < 10 && !enabled; w++) {
        enabled = await edit.isEnabled().catch(() => false);
        if (!enabled) {
          const s2 = await grabNew();
          if (s2) { shot = s2; break; }
          await page.waitForTimeout(3000);
        }
      }
      if (shot) break;
      if (!enabled) { log.push(['edit still disabled - response never settled']); break; }
      await edit.click();
      await page.waitForTimeout(2000);
      const box = page.locator('[contenteditable="true"][aria-label="Enter a prompt for Gemini"]')
                      .filter({ hasText: 'Output ONLY the drawing' }).first();
      if (!(await box.count())) { log.push(['no edit box']); await clickByText('Cancel'); break; }
      await box.click();
      await page.keyboard.press('ControlOrMeta+End');
      await page.keyboard.type(' ');
      await page.waitForTimeout(700);
      if (!(await clickByText('Update'))) { log.push(['no Update button']); break; }
      wait = await waitForImage(90);
      shot = wait.shot;
      // Same treatment after the retry send: a still-busy ceiling gets more
      // time, not another interruption.
      for (let ext = 0; !shot && wait.ceilingBusy && ext < 6; ext++) {
        log.push(['still genuinely busy after retry, extending wait', ext + 1]);
        wait = await waitForImage(90);
        shot = wait.shot;
      }
    }

    // thread/inThread are returned explicitly in EVERY exit path below, not
    // just kept in globalThis - confirmed by direct test that globalThis does
    // NOT persist between separate browser_run_code_unsafe calls (a counter
    // set in one call read back as undefined in the next). Relying on
    // globalThis.__THREAD across calls silently started a BRAND NEW thread on
    // every call instead of continuing the primed one, and the caller has to
    // pass thread/inThread back in explicitly as __THREAD/__IN_THREAD next
    // time, read from this result, not from any assumed persisted state.
    // ALSO written back to globalThis.__THREAD, not just returned: within one
    // call (N>1), each subsequent oneFrame() reads globalThis.__THREAD at its
    // own top, and without this write it only ever sees the literal string
    // 'new' set during fresh-thread setup, so THREAD==='new' stayed true for
    // every single frame and each one started its own brand new thread
    // instead of continuing - four frames, four separate threads, all in one
    // call. The explicit return value remains the only thing that matters
    // ACROSS separate calls (globalThis itself does not persist that far).
    const hereNow = () => page.url().split('/app/')[1] || THREAD;

    if (!shot) {
      log.push(['FAILED', await lastText()]);
      globalThis.__SKIP.push(it.file);
      const t = hereNow();
      globalThis.__THREAD = t;
      return { file: it.file, beat: it.n, ok: false, skippedNow: true, log,
               thread: t, inThread: globalThis.__IN_THREAD };
    }

    globalThis.__IN_THREAD++;
    const res = await page.request.post(B + '/img/' + it.file, {
      data: shot.b64, headers: { 'Content-Type': 'text/plain' }
    });
    const body = await res.text();
    // A 409 means the bytes match a frame already on disk: a mis-capture, NOT a
    // success. Report it as a failure so the frame is retried rather than banked.
    log.push([res.ok() ? 'SAVED' : 'REJECTED', shot.w + 'x' + shot.h, body.slice(0, 110)]);
    const here = hereNow();
    globalThis.__THREAD = here;
    const state = await (await page.request.get(B + '/state')).json();
    return { file: it.file, beat: it.n, ok: res.ok(), size: shot.w + 'x' + shot.h,
             saved_total: state.saved, of: COUNT, log,
             thread: here, inThread: globalThis.__IN_THREAD };
  };

  const N = Math.min(globalThis.__N || 1, 4);
  const results = [];
  for (let pass = 0; pass < N; pass++) {
    const r = await oneFrame(page);
    results.push(r);
    if (r.done || r.ABORT) break;
  }
  const last = results[results.length - 1];
  return { frames: results.length, results,
           saved_total: results.length ? last.saved_total : null,
           // Carry these into the NEXT call's shim as __THREAD/__IN_THREAD -
           // globalThis will not do it for you.
           thread: last ? last.thread : undefined,
           inThread: last ? last.inThread : undefined };
}
