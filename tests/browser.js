import {readFile} from 'node:fs/promises'
import {chromium,firefox} from 'playwright'
import {server} from '../playground/server.js'
import assert from 'node:assert/strict'

server.listen(0,'127.0.0.1')
let browser
try {
  if (process.env.CDP) browser = await chromium.connectOverCDP(process.env.CDP)
  else if (process.env.FAUNA_BROWSER==='firefox') browser = await firefox.launch({timeout:15000})
  else browser = await chromium.launch({timeout:15000,executablePath:process.env.CHROME_PATH,args:['--enable-unsafe-swiftshader']})
  const page = browser.contexts()[0] ? await browser.contexts()[0].newPage() : await browser.newPage()
  await page.setViewportSize({width:1280,height:800})
  const errors = []
  page.on('pageerror', e=>{errors.push(e.message); console.error(e)})
  page.on('console', m=>{if(m.type()==='error'){errors.push(m.text());console.error(m.text())}})
  page.setDefaultTimeout(9000)
  await page.goto('http://127.0.0.1:'+server.address().port+(process.env.FAUNA_CPU?'/?cpu#aves/garajau_real':'/'))
  await page.waitForSelector('nav button[aria-current=true]',{timeout:10000})
  const models = JSON.parse(await readFile('models/catalogo.json'))
  const clips = JSON.parse(await readFile('animated/index.json'))
  assert.equal(await page.locator('nav button').count(),Object.keys(models).length)
  for (const risk of ['threatened','LC','DD','VU','EN','CR']) {
    await page.selectOption('#risk',risk)
    const categories = risk==='threatened' ? ['CR','EN','VU'] : [risk]
    const expected = Object.values(models).filter(m=>categories.includes(m.ameaca))
    assert.equal(await page.locator('nav button').count(),expected.length,risk)
  }
  await page.selectOption('#risk','')
  await page.selectOption('#movement','Nadar')
  assert.equal(await page.locator('nav button').count(),Object.values(clips).filter(c=>c==='Nadar').length)
  assert.equal(await page.getAttribute('#high','aria-pressed'),'true')
  const snap=async name=>{
    await page.waitForTimeout(450)
    if(process.env.SHOTS) await page.screenshot({path:process.env.SHOTS+'/'+name+'.png',timeout:5500})
  }
  await snap('inicio')
  await page.click('#compare')
  await page.waitForSelector('#compare[aria-pressed=true]')
  await snap('comparar')
  await page.mouse.move(800,400)
  await page.mouse.down()
  await page.mouse.move(920,430,{steps:4})
  await page.mouse.up()
  await snap('orbita')
  await page.click('#compare')
  await page.selectOption('#habitat','mar')
  await page.click('#low')
  for (const b of (await page.locator('nav button').all()).slice(0,6)) {
    await b.click()
    await page.waitForSelector('output',{state:'hidden'})
    assert.equal(await b.getAttribute('aria-current'),'true')
    await page.click('#pause')
    await page.selectOption('#clip','Automático')
    if (process.env.SHOTS) await page.screenshot({path:process.env.SHOTS+'/'+(await b.getAttribute('data-key')).split('/')[1]+'.png'})
  }
  await page.selectOption('#movement','')
  await page.selectOption('#group','anfibios')
  await page.locator('[data-key="anfibios/perereca_de_alcatrazes"]').click()
  await page.waitForSelector('output',{state:'hidden'})
  await page.waitForSelector('#player',{state:'visible'})
  assert.match(await page.getAttribute('#source','href'),/vol5\.pdf#page=76$/)
  await page.setViewportSize({width:390,height:844})
  await page.fill('#search','perereca')
  await snap('mobile')
  assert.ok(await page.locator('nav button').count())
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  assert.deepEqual(errors,[])
  console.log('Catálogo, seis animações, movimentos e layout móvel OK')
} finally {
  await browser?.close()
  server.close()
}
