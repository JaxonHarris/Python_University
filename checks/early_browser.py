"""Exercise L000–L012 offline using fresh, synthetic browser state."""
from pathlib import Path
import sys

from playwright.sync_api import expect, sync_playwright

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from checks.test_pack_audit import classroom, PINS


def main():
    total=0
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for n,pins in enumerate(PINS):
            page=browser.new_page(offline=True,viewport={'width':360,'height':780})
            page.set_default_timeout(3000)
            page.clock.install()
            errors=[]
            page.on('pageerror',lambda err:errors.append(str(err)))
            page.goto(classroom(n).as_uri())
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),n
            get=page.locator
            start=get('#startBtn')
            start.click()
            page.clock.fast_forward(2300)
            start.click()
            frozen=get('#timer').inner_text()
            assert frozen!='00:00'
            page.clock.fast_forward(2100)
            expect(get('#timer')).to_have_text(frozen)
            start.click()
            page.clock.fast_forward(1801000)
            expect(get('#timer')).to_have_text('30:00')
            expect(start).to_be_disabled()
            get('#resetBtn').click()
            expect(get('#timer')).to_have_text('00:00')
            expect(start).to_be_enabled()
            if n==1:
                for item in get('#diag .q').all():
                    item.locator('.opt').first.press('Enter')
                assert get('#diag [aria-pressed=true]').count()==3
            questions=get('.q[data-q]')
            assert questions.count()>0
            for q in questions.all():
                total+=1
                good=q.locator('[data-correct="1"]')
                assert good.count()==1,(n,q.inner_text())
                bad=q.locator('.opt:not([data-correct="1"])').first
                bad.press('Space')
                expect(q.locator('.feedback')).to_contain_text('Try again')
                good.press('Enter')
                expect(q.locator('.feedback')).to_contain_text('Correct')
                assert q.locator('[aria-pressed=true]').count()==1
            boxes=get('[id^=runbox]')
            assert boxes.count()==len(pins)
            for box in boxes.all():
                box.locator('.trace').click()
                out=box.locator('pre')
                assert out.inner_text() and 'Predict' not in out.inner_text()
                box.locator('textarea').fill('# synthetic edit')
                box.locator('.trace').click()
                expect(out).to_contain_text('differs')
                with page.expect_download() as dl:
                    box.locator('.saveCode').click()
                assert dl.value.path().read_text()=='# synthetic edit'
            get('#exit').fill('Synthetic trace')
            with page.expect_download() as dl:
                get('#saveExit').click()
            assert dl.value.suggested_filename==f'lesson_{n:03}_exit.txt'
            assert dl.value.path().read_text()=='Synthetic trace'
            assert not errors,(n,errors)
            page.close()
        browser.close()
    print('PASS 13 lessons, timers, keyboard predictions',total,'and synthetic downloads')


if __name__=='__main__':
    main()
