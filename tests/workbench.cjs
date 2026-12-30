// A synthetic browser check. No server, database or staff credentials are used.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const staticRoot = path.resolve(__dirname, '../hospital/static');
const base = 'http://127.0.0.1:8103/';
const cases = Array.from({length:40}, (_,i)=>({
  id:'test-'+i, ticket:'I-'+String(i+1).padStart(3,'0'), done:i%4===3,
  patient:'P-'+i, sex:i%2?'M':'F', age:65, date:'2100-01-01', diagnosis:'Demo'
}));
const board = {
  name:'Demo', job:'主治医生', unit:'综合内科', duty:'模拟复核', actions:['完成诊疗复核'],
  fields:['profile','diagnosis','labs','team'], until:'2100-01-01T12:00:00Z', cases
};
const labs = Array.from({length:3000}, (_,i)=>({
  time:'2100-01-01 10:00', name:'Test '+i, result:'1', unit:'mmol/L', flag:i%13===0
}));

async function verify(browser){
  const page = await browser.newPage({viewport:{width:1366,height:768}});
  const errors = [];
  page.on('pageerror',e=>errors.push(e.message));
  page.setDefaultTimeout(5000);
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
  let submissions = 0;
  let resume;
  const delayed = new Promise(resolve=>{resume = resolve});
  await page.route('**/*',async route=>{
    const url = route.request().url();
    assert.ok(url.startsWith(base));
    const file = url.slice(base.length) || 'index.html';
    if(file==='favicon.ico') return route.fulfill({status:204});
    if(!file.startsWith('inpatient/')) return route.fulfill({path:path.join(staticRoot,file)});
    if(file==='inpatient/session') return route.fulfill({json:{present:true}});
    if(file==='inpatient/board') return route.fulfill({json:board});
    const [, ,id,action] = file.split('/');
    const c = cases.find(item=>item.id===id);
    assert.ok(c);
    if(action==='complete'){
      submissions++;
      assert.deepEqual(route.request().postDataJSON(),{task:board.actions[0]});
      c.done = true;
      return route.fulfill({json:{done:true}});
    }
    if(c===cases[0]) await delayed;
    return route.fulfill({json:{...c,labs,team:[{name:'Demo',job:'主治医生',done:c.done}]}});
  });
  await page.goto(base);
  await page.waitForSelector('#find');
  assert.equal(await page.textContent('#refresh'),'刷新工作台');
  assert.equal(await page.textContent('#logout'),'退出登录');
  await page.fill('#find','I-00');
  await page.click('[data-mode=pending]');
  assert.equal(await page.locator('.row:visible').count(),7);
  const first = page.waitForRequest('**/cases/test-0');
  await page.click('[data-id=test-0]');
  await first;
  await page.click('[data-id=test-1]');
  await page.waitForSelector('#complete');
  resume();
  assert.equal(await page.textContent('article h2'),'I-002');
  const timings = await page.evaluate(async ()=>{
    const samples = [];
    const next = ()=>new Promise(resolve=>requestAnimationFrame(resolve));
    for(let i=0;i<5;i++){
      document.querySelector('[data-key=team]').click();
      await next();
      const t = performance.now();
      document.querySelector('[data-key=labs]').click();
      await next();
      await next();
      samples.push(Math.round(performance.now()-t));
    }
    return samples;
  });
  console.log('4x CPU, lab tab through two animation frames (ms)',timings);
  assert.equal(await page.locator('article tbody tr').count(),50);
  assert.equal(await page.textContent('#back'),'返回队列');
  assert.equal(await page.textContent('#prev'),'上一页');
  assert.equal(await page.textContent('#next'),'下一页');
  assert.equal(await page.locator('article tbody tr:first-child td:last-child').textContent(),'异常');
  assert.equal(await page.locator('article tbody tr:nth-child(2) td:last-child').textContent(),'未标异常');
  for(const selector of ['#list','article .scroll']){
    assert.ok(await page.locator(selector).evaluate(el=>{
      el.scrollTop = 40;
      const scrolled = el.scrollTop>0;
      el.scrollTop = 0;
      return scrolled;
    }));
  }
  await page.check('#flagged');
  assert.equal(await page.locator('article tbody tr:not(.abnormal)').count(),0);
  for(let i=0;i<4;i++) await page.click('#next');
  assert.equal(await page.textContent('#range'),'201–231 / 231');
  assert.equal(await page.locator('#next').isDisabled(),true);
  assert.equal(await page.locator('article tbody tr').count(),31);
  await page.click('#prev');
  await page.uncheck('#flagged');
  assert.equal(await page.textContent('#range'),'1–50 / 3000');
  const refreshed = page.waitForResponse('**/cases/test-1');
  await page.click('#refresh');
  await refreshed;
  await page.waitForSelector('#complete');
  assert.equal(await page.inputValue('#find'),'I-00');
  assert.equal(await page.textContent('article h2'),'I-002');
  for(const width of [1024,800,390,320]){
    await page.setViewportSize({width,height:720});
    assert.ok(await page.evaluate(()=>document.body.scrollWidth<=innerWidth));
  }
  page.once('dialog',d=>d.accept());
  await page.click('#complete');
  await page.waitForSelector('#notice:not(:empty)');
  assert.equal(submissions,1);
  assert.equal(await page.locator('.row:visible').count(),6);
  await page.click('[data-mode=done]');
  await page.click('[data-id=test-1]');
  await page.waitForSelector('#complete');
  assert.equal(await page.isDisabled('#complete'),true);
  await page.click('#back');
  assert.equal(await page.locator('article tbody tr').count(),0);
  assert.deepEqual(errors,[]);
}

(async ()=>{
  const browser = await chromium.launch({channel:process.env.PLAYWRIGHT_CHANNEL});
  try{ await verify(browser); }
  finally{ await browser.close(); }
})().catch(error=>{console.error(error);process.exitCode=1});
