import csv,io,re
from pathlib import Path
from playwright.sync_api import expect, sync_playwright
from manuals import check_ui, BASE
here=Path(__file__).absolute().parent

def run(browser,width,offline=False):
    mobile=width<=480
    height=844 if mobile else 950
    ctx=browser.new_context(viewport={'width':width,'height':height},is_mobile=mobile,has_touch=mobile,accept_downloads=True)
    if offline:
        html=(here.parent/'app/site/index.html').read_bytes()
        ctx.set_offline(True)
        ctx.route(BASE,lambda r:r.fulfill(body=html,content_type='text/html; charset=utf-8'))
    else: ctx.route("**/*",lambda r:r.continue_() if r.request.url.startswith(BASE) else r.abort())
    p=ctx.new_page()
    p.set_default_timeout(4500)
    errors=[]
    p.on('pageerror',lambda err:errors.append(str(err)))
    e=p.locator
    def click(el):
        if type(el) is str: el=e(el)
        el.tap() if mobile else el.click()
    def shot(name):
        check_ui(p)
        p.wait_for_timeout(260)
        p.screenshot(path=here/f"ins-{name}{width}.png")
    def progress(n):expect(e('.progress-block progress')).to_have_attribute("value",str(n))
    def export(el):
        with p.expect_download() as d:
            click(el)
        assert d.value.suggested_filename.startswith('TCLOCS-inspection')
        with d.value.path().open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
        assert len(rows)==30
        return rows
    try:
        p.goto(BASE)
        p.get_by_role('searchbox').fill('Honda PCX 125')
        click(e('.model-button').first)
        click('.inspect-model')
        expect(e('.chosen-bike')).to_contain_text('PCX 125')
        expect(e('.guide-link')).to_be_visible()
        e('#odometer').fill('2345.1')
        e('.mileage select').select_option('km')
        click('.review-link')
        expect(e('.report .primary')).to_be_disabled()
        expect(e('.review-stats')).to_contain_text('30 unchecked')
        click('.incomplete .link')
        progress(0)
        click(e('.choose-pass').first)
        progress(1)
        click(e('.choose-pass').first)
        progress(0)
        click(e('.choose-issue').first)
        expect(e('.issues-notice')).to_contain_text('Do not ride')
        e('.inspection-note').fill('Damage to front tyre, left side')
        p.reload()
        progress(1)
        expect(e('.inspection-note')).to_have_value('Damage to front tyre, left side')
        expect(e('#odometer')).to_have_value('2345.1')
        expect(e('.mileage select')).to_have_value('km')
        expect(e('.choose-issue').first).to_have_attribute('aria-pressed','true')
        shot('fault')
        print(width,'bike, undo, incomplete review, issue, notes, reload OK',flush=True)
        n=1
        for i,num in enumerate([5,5,7,6,5,2]):
            section=e('.inspection-item')
            expect(section).to_have_count(num)
            if i==1: shot('controls')
            if i==2:click('.theme')
            if i==4:shot('chassis')
            check_ui(p)
            for k,row in enumerate(section.all()):
                if i==k==0:continue
                selection='.choose-na' if (i,k) in [(1,2),(5,1)] else '.choose-pass'
                click(row.locator(selection))
                n+=1
                progress(n)
            click('.next-step')
        expect(e('.review-stats')).to_contain_text('27 passed')
        expect(e('.review-stats')).to_contain_text('2 N/A')
        expect(e('.review-stats')).to_contain_text('1 issue')
        expect(e('.report .primary')).to_be_enabled()
        e('#inspection-notes').fill('Replace front tyre\nRecheck before riding')
        click('.report .primary')
        expect(e('.report h2')).to_have_text('Inspection report')
        expect(e('.issues-notice')).to_contain_text('Damage to front tyre')
        shot('report')
        p.reload()
        expect(e('.report h2')).to_have_text('Inspection report')
        expect(e('.final-mileage')).to_contain_text('2345.1 km')
        click('.issues-notice button')
        expect(e('#review-0 .result-line').first).to_contain_text('Damage to front tyre')
        assert not e('.report textarea').count()
        rows=export('.report .checks-heading .outline')
        assert all(r['Status']=='Completed' and r['Completed (UTC)'] and r['Motorcycle'].startswith('Honda PCX') and r['Odometer']=='2345.1' and r['Units']=='km' and r['Inspection notes'].endswith('Recheck before riding') for r in rows)
        assert rows[0]['Result']=='Issue' and rows[0]['Item notes']=='Damage to front tyre, left side'
        assert sum(r['Result']=='N/A' for r in rows)==2
        print(width,'six sections, 30 checks, completion lock, issue report and CSV OK',flush=True)
        click('.inspection-tools .primary')
        shot('picker')
        e('.picker input').fill('Our custom motorcycle')
        click('.custom-bike')
        expect(e('.chosen-bike')).to_contain_text('Our custom motorcycle')
        progress(0)
        click(e('.choose-pass').first)
        click('.next-step')
        click('.inspection-tools .outline')
        expect(e('.journal-name')).to_have_count(2)
        shot('history')
        click(e('.journal-name').last)
        expect(e('.report h2')).to_have_text('Inspection report')
        click('.inspection-tools .outline')
        click(e('.journal-name').first)
        progress(1)
        expect(e('.checks-heading h2')).to_contain_text('Controls')
        click('.chosen-bike')
        e('.picker input').fill('PCX125')
        click(e('.picker-row:not(.custom-bike)').first)
        expect(e('.chosen-bike')).to_contain_text('PCX 125')
        progress(0)
        click('.inspection-tools .outline')
        expect(e('.journal-name')).to_have_count(3)
        click(e('[aria-label^="Delete inspection"]').first)
        click('.confirm-delete .outline')
        expect(e('.journal-name')).to_have_count(3)
        click(e('[aria-label^="Delete inspection"]').first)
        click('.confirm-delete .primary')
        expect(e('.journal-name')).to_have_count(2)
        click('.drawer .close')
        p.reload()
        progress(0)
        click('.inspection-tools .outline')
        expect(e('.journal-name')).to_have_count(2)
        assert not errors,errors
        print(width,'history, custom bike, resume, switch, delete, dark theme OK. Offline:',offline,flush=True)
    except Exception:
        p.screenshot(path=here/f"ins-err{width}.png")
        print(errors,p.url,p.locator('body').inner_text()[:320])
        raise
    finally:ctx.close()

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
    for w in [390,1400,320]:
        run(b,w,offline=w==320)
    b.close()
