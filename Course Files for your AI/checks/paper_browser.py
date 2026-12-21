"""Exercise the offline paper player in a new browser, with synthetic responses."""
from pathlib import Path
import sys
from playwright.sync_api import expect, sync_playwright

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.exam_page import ROOT, PAPERS, read


def main():
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for paper,target in PAPERS.items():
            data=read(paper)
            size=len(data['questions'])
            minutes=data['minutes']
            for expire in [False,True]:
                page=browser.new_page(offline=True,viewport={'width':375 if expire else 1200,'height':780})
                page.set_default_timeout(3000)
                errors=[]
                page.on('pageerror',lambda exc:errors.append(str(exc)))
                page.clock.install()
                page.goto((ROOT/target).as_uri())
                fields=page.locator('textarea')
                expect(fields).to_have_count(size)
                choices=sum(1 for q in data['questions'] if 'options' in q)
                expect(page.locator('article li')).to_have_count(4*choices)
                if choices:
                    expect(page.locator('article ol').last).to_be_hidden()
                expect(fields.first).to_be_hidden()
                page.emulate_media(media='print')
                expect(page.locator('article').last).to_be_visible()
                expect(fields.first).to_be_hidden()
                page.emulate_media(media='screen')
                expect(page.locator('#clock')).to_have_text(f'{minutes:02}:00')
                page.locator('#start').click()
                if choices:
                    expect(page.locator('article ol').last).to_be_visible()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                fields.first.fill('Ω synthetic\n<img src=x onerror=alert(1)>')
                fields.last.fill('last response')
                expect(page.locator('#count')).to_have_text(f'2 / {size} filled')
                page.locator('#finish').click()
                expect(page.locator('#left')).to_contain_text(f'{size-2} unanswered')
                page.locator('#cancel').click()
                expect(fields.last).to_be_editable()
                page.locator('#finish').click()
                if expire:
                    page.clock.fast_forward(minutes*60000+500)
                    expect(page.locator('#status')).to_contain_text('Time expired')
                    expect(page.locator('#clock')).to_have_text('00:00')
                else:
                    page.locator('#lock').click()
                    expect(page.locator('#status')).to_contain_text('Finished')
                expect(page.locator('#confirm')).to_be_hidden()
                expect(fields.first).not_to_be_editable()
                expect(fields.last).not_to_be_editable()
                expect(page.locator('img')).to_have_count(0)
                with page.expect_download() as event:
                    page.locator('#save').click()
                download=event.value
                assert download.suggested_filename==paper+'-answers.txt'
                text=download.path().read_text()
                assert 'Ω synthetic\n<img src=x onerror=alert(1)>' in text
                assert text.endswith('last response\n') and text.count('[blank]')==size-2
                assert all(text.count('\n'+q['id']+'\n')==1 for q in data['questions'])
                if expire:assert f'Time expired · {minutes*60} seconds' in text
                assert not errors,errors
                page.close()
            print('PASS',paper,'print, mobile layout, cancel, manual lock, timed lock and export')
        browser.close()


if __name__=='__main__':
    main()
