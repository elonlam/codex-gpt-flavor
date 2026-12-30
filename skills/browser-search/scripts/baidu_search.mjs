#!/usr/bin/env node
// 百度浏览器搜索（Edge headless + 持久 profile）：免 key、免额度、~2 秒/次。
// 用法:
//   node baidu_search.mjs "关键词" [--count 8] [--json] [--headed] [--timeout 20000]
import { createRequire } from 'node:module';
import { existsSync, mkdirSync } from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SKILL_DIR = path.resolve(__dirname, '..');
const PROFILE_DIR = path.join(SKILL_DIR, 'profile');

const EDGE = ['C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', 'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe'].find(existsSync);
if (!EDGE) { console.error('找不到 msedge.exe'); process.exit(1); }

function loadPlaywright() {
  const appData = process.env.APPDATA || path.join(os.homedir(), 'AppData', 'Roaming');
  const cands = [
    path.join(appData, 'npm', 'node_modules', '@playwright', 'cli', 'package.json'),
    path.join(appData, 'npm', 'node_modules', '@playwright', 'cli', 'node_modules', 'playwright-core', 'package.json'),
    path.join(appData, 'npm', 'node_modules', 'playwright-core', 'package.json'),
  ];
  for (const c of cands) {
    if (!existsSync(c)) continue;
    try { return createRequire(c)('playwright-core'); } catch {}
  }
  return null;
}

const pw = loadPlaywright();
if (!pw) { console.error('找不到 playwright-core（需要全局 @playwright/cli 或 playwright）'); process.exit(1); }

const argv = process.argv.slice(2);
let query = [], count = 8, json = false, headed = false, timeout = 20000, fetchUrl = null, maxChars = 6000;
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === '--count') count = parseInt(argv[++i], 10) || 8;
  else if (a === '--json') json = true;
  else if (a === '--headed') headed = true;
  else if (a === '--timeout') timeout = parseInt(argv[++i], 10) || 20000;
  else if (a === '--fetch') fetchUrl = argv[++i];
  else if (a === '--max-chars') maxChars = parseInt(argv[++i], 10) || 6000;
  else query.push(a);
}
const q = query.join(' ').trim();
if (!q && !fetchUrl) { console.error('用法: node baidu_search.mjs "关键词" [--count 8] [--json] [--headed]  或  --fetch <URL> [--max-chars 6000]'); process.exit(1); }

const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0';

mkdirSync(PROFILE_DIR, { recursive: true });
const t0 = Date.now();
let ctx;
try {
  ctx = await pw.chromium.launchPersistentContext(PROFILE_DIR, {
    executablePath: EDGE, headless: !headed, locale: 'zh-CN', userAgent: UA,
    viewport: { width: 1280, height: 800 }, args: ['--disable-blink-features=AutomationControlled'],
  });
  const page = ctx.pages()[0] || await ctx.newPage();
  if (fetchUrl) {
    await page.goto(fetchUrl, { waitUntil: 'domcontentloaded', timeout: timeout + 10000 });
    await page.waitForTimeout(1200);
    const p = await page.evaluate((mx) => {
      const title = document.title || '';
      const main = document.querySelector('article, main, [role="main"], .body[role]');
      const src = (main && main.innerText && main.innerText.trim().length > 300) ? main.innerText : (document.body ? document.body.innerText : '');
      const text = src.replace(/\n{3,}/g, '\n\n').trim();
      return { title, text: text.length > mx ? text.slice(0, mx) + '\n…（已截断，共 ' + text.length + ' 字）' : text };
    }, maxChars);
    if (json) console.log(JSON.stringify({ url: fetchUrl, finalUrl: page.url(), title: p.title, text: p.text }, null, 1));
    else { console.log('TITLE: ' + p.title + '\nURL: ' + page.url() + '\n-----'); console.log(p.text); }
    process.exitCode = 0;
  } else {
  await page.goto('https://www.baidu.com/s?wd='
 + encodeURIComponent(q) + '&ie=utf-8', { waitUntil: 'domcontentloaded', timeout });
  try { await page.waitForSelector('div.result h3, #captcha, .passMod, .vcode-body', { timeout: 8000 }); } catch {}
  const r = await page.evaluate((max) => {
    const isCaptcha = /安全验证/.test(document.title) || !!document.querySelector('#captcha, .passMod, .vcode-body');
    const items = []; const seen = new Set();
    for (const b of document.querySelectorAll('div.result, div.c-container')) {
      const a = b.querySelector('h3 a'); if (!a) continue;
      const title = (a.innerText || '').replace(/\s+/g, ' ').trim(); if (!title) continue;
      const key = title + '|' + (b.getAttribute('mu') || '');
      if (seen.has(key)) continue; seen.add(key);
      const url = b.getAttribute('mu') || a.href || '';
      if (!/^https?:/i.test(url)) continue;
      let snippet = '';
      for (const sel of ['.c-abstract', '[class*="content-right"]', '.c-color-text']) {
        const el = b.querySelector(sel); if (el && el.innerText && el.innerText.trim()) { snippet = el.innerText; break; }
      }
      if (!snippet) {
        const full = (b.innerText || '').replace(/\s+/g, ' ').trim();
        snippet = full.startsWith(title) ? full.slice(title.length).trim() : full;
      }
      snippet = snippet.replace(/\s+/g, ' ').trim().slice(0, 300);
      items.push({ title, url, snippet });
      if (items.length >= max) break;
    }
    return { captcha: isCaptcha, pageTitle: document.title, items };
  }, count);

  if (json) {
    console.log(JSON.stringify({ query: q, engine: 'baidu-browser', captcha: r.captcha, elapsedMs: Date.now() - t0, items: r.items }, null, 1));
  } else if (r.captcha) {
    console.log('百度弹了验证码（安全验证）。稍后再试，或换 modsearch。');
  } else if (!r.items.length) {
    console.log('(没有解析到结果，页面标题: ' + r.pageTitle + ')');
  } else {
    r.items.forEach((it, i) => console.log(`${i + 1}. ${it.title}\n   ${it.url}\n   ${it.snippet.slice(0, 160)}`));
  }
  if (r.captcha) process.exitCode = 2;
  }
} catch (e) {
  console.error('browser search failed: ' + (e && e.message ? e.message : e));
  process.exitCode = 1;
} finally {
  try { await ctx?.close(); } catch {}
}
