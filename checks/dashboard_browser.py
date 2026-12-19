"""Optional Playwright smoke tests. Only isolated browser state and synthetic data."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0,str(ROOT))
from checks.early_browser import exercise
URL = (ROOT/'dashboard/index.html').as_uri()


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(offline=True, viewport={'width':1200,'height':850})
        page.set_default_timeout(3500)
        errors = []
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        page.clock.set_fixed_time('2026-12-19T06:00:00Z')
        page.goto(URL)
        get = lambda name:page.locator('#'+name)
        click = lambda name:get(name).click()
        def view(name):
            page.locator('header a[href="#'+name+'"]').last.click()
            expect(get(name)).to_be_visible()
        def download(name):
            with page.expect_download() as saved:click(name)
            return saved.value.path().read_bytes()
        def upload(name,body):
            get(name).set_input_files({'name':'synthetic.json','mimeType':'application/json','buffer':body})
        def review_dates(start,recalls):
            return page.evaluate("""([day,recalls])=>{
                const events=recalls.map(recalled=>({item:'01:0',at:day+'T17:00:00Z',type:'review',recalled}));
                return events.map((_,i)=>Ledger.summarize({events:events.slice(0,i+1)}).reviews.get('01:0').due);
            }""",[start,recalls])
        assert review_dates('2027-03-01',[True]*5+[False])==[
            '2027-03-02','2027-03-04','2027-03-08','2027-03-15','2027-03-31','2027-03-02']
        for start,due in [('2026-12-24','2026-12-26'),('2026-12-31','2027-01-02'),
                          ('2027-01-16','2027-01-19'),('2027-02-13','2027-02-16'),
                          ('2027-05-29','2027-06-01'),('2027-06-17','2027-06-21'),
                          ('2027-07-03','2027-07-06')]:
            assert review_dates(start,[True])==[due]
        for stage in range(1,6):
            assert page.locator('#activity option').filter(has_text=f'Stage {stage} midterm').count()==1
        view('results')
        click('newAttempt')
        expect(page.get_by_role('dialog',name='Record attempt')).to_be_visible()
        page.keyboard.press('Escape')
        expect(get('modal')).to_be_hidden()
        expect(get('newAttempt')).to_be_focused()
        view('desk')
        expect(get('topic')).to_contain_text('Types')
        expect(get('launch')).to_have_attribute('target','_blank')
        expect(get('tasks')).to_contain_text('Overdue')
        expect(page.locator('a[href="../lessons/stage_02/project.md"]')).to_be_visible()
        click('done')
        expect(get('topic')).to_contain_text('Variables')
        view('schedule')
        get('kind').select_option('homework')
        packs=get('deck').locator('option').count()
        expect(page.locator('#agenda .row')).to_have_count(packs)
        page.locator('#agenda button').first.click()
        get('onlyOpen').check()
        expect(page.locator('#agenda .row')).to_have_count(packs-1)
        view('review')
        for key in [f'{n:02}' for n in range(1,packs+1)]:
            get('deck').select_option(key)
            expect(get('back')).to_be_hidden()
            click('reveal')
            expect(get('back')).to_be_visible()
            click('recall')
        view('results')
        expect(get('grades')).to_contain_text('Ungraded')
        def attempt(item,score,grade=None,exam=None):
            click('newAttempt')
            get('activity').select_option(item)
            if exam:get('exam').fill(exam)
            else:get('skill').fill('Tracing')
            get('raw').fill(str(score))
            if grade is not None:get('grade').fill(str(grade))
            get('feedback').fill('<img src=x onerror=alert(1)>')
            page.locator('#entry button[type="submit"],#entry button:not([type])').click()
            expect(get('modal')).to_be_hidden()
        attempt('quiz-Week-1',70,65)
        expect(get('skills')).to_contain_text('Retake')
        attempt('quiz-Week-1',85)
        expect(get('skills')).to_contain_text('Mastered')
        expect(get('grades')).to_contain_text('65%')
        expect(page.locator('#history img')).to_have_count(0)
        attempt('Stage 2 midterm',85,86)
        expect(get('grades')).to_contain_text('Stage 2 midterm')
        expect(get('grades')).to_contain_text('86%')
        attempt('Portfolio 2',90,88)
        expect(get('grades')).to_contain_text('Portfolio 2')
        expect(get('grades')).to_contain_text('88%')
        for id in ['PCAP-A','pcap-a','A','Form A','PCAP-B']:attempt('PCAP',91,exam=id)
        expect(page.locator('#certs .row').filter(has_text='PCAP')).to_contain_text('2 / 3')
        attempt('PCAP',89,exam='PCAP-C')
        expect(page.locator('#certs .row').filter(has_text='PCAP')).to_contain_text('2 / 3')
        attempt('PCAP',90,exam='PCAP-C')
        expect(page.locator('#certs .row').filter(has_text='PCAP')).to_contain_text('Study target met')
        for id in ['A','A','B','C']:attempt('PCEP',90,exam=id)
        expect(page.locator('#certs .row').filter(has_text='PCEP')).to_contain_text('Study target met')
        view('records')
        view('results')
        attempt('Stage 5 capstone',89)
        expect(get('grades')).to_contain_text('Stage 5 capstone')
        attempt('Stage 5 final',95,90)
        expect(get('grades')).to_contain_text('Stage 5 final')
        view('records')
        prior=download('save')
        obj=json.loads(prior)
        assert len(obj['events'])==19+packs
        invalid=[b'no json',json.dumps(dict(obj,version=99)).encode(),
                 json.dumps(dict(obj,events=obj['events']*2)).encode(),
                 json.dumps(dict(obj,events=[dict(obj['events'][-1],raw=101)])).encode()]
        for body in invalid:
            upload('upload',body)
            expect(get('preview')).to_contain_text('Import rejected')
            expect(get('backupSteps')).to_be_hidden()
        assert download('save')==prior
        view('desk')
        click('done')
        view('records')
        upload('upload',prior)
        expect(get('replace')).to_be_disabled()
        backup=download('backup')
        assert len(json.loads(backup)['events'])==len(obj['events'])+1
        upload('verify',prior)
        expect(get('preview')).to_contain_text('mismatch')
        expect(get('replace')).to_be_disabled()
        upload('verify',backup)
        expect(get('replace')).to_be_enabled()
        click('replace')
        assert download('save')==prior
        page.set_viewport_size({'width':375,'height':780})
        for name in ['desk','schedule','review','results','records']:
            view(name)
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),name
        view('schedule')
        get('kind').select_option('class')
        get('onlyOpen').uncheck()
        print_urls = page.locator('#agenda a[aria-label^="Print copy"]').evaluate_all('aa=>aa.map(a=>a.href)')
        print_urls.append((ROOT/'lessons/lesson_000/lesson_000_printable.html').as_uri())
        assert len(set(print_urls))==3*packs+1
        print_page=browser.new_page(offline=True)
        print_page.emulate_media(media='print')
        for url in print_urls:
            print_page.goto(url)
            body=print_page.locator('body').inner_text()
            assert len(body)>1500 and 'exit ticket' in body.lower(),url
            assert print_page.locator('textarea, script, [data-correct]').count()==0
            assert print_page.pdf(format='Letter').startswith(b'%PDF')
        print('PASS',len(print_urls),'offline print handouts')
        lesson=browser.new_page(offline=True,viewport={'width':375,'height':780})
        lesson.on('pageerror',lambda e:errors.append(str(e)))
        lesson.clock.install()
        for n in range(13,packs*3+1):
            path=ROOT/f'lessons/week_{(n-1)//3+1:02}/class_{n:03}.html'
            lesson.goto(path.as_uri())
            if lesson.locator('#startBtn').count():
                exercise(lesson,n)
                continue
            expect(lesson.locator('#clock')).to_have_text('30:00')
            lesson.locator('#start').click()
            lesson.clock.fast_forward(2100)
            lesson.locator('#start').click()
            frozen=lesson.locator('#clock').inner_text()
            assert frozen.startswith('29:')
            lesson.clock.fast_forward(2000)
            expect(lesson.locator('#clock')).to_have_text(frozen)
            lesson.locator('#reset').click()
            expect(lesson.locator('#clock')).to_have_text('30:00')
            lesson.locator('#start').click()
            lesson.clock.fast_forward(1801000)
            expect(lesson.locator('#clock')).to_have_text('Time up')
            lesson.locator('#exit').fill('Synthetic response')
            with lesson.expect_download() as dl:lesson.locator('#save').click()
            assert dl.value.suggested_filename==f'lesson_{n:03}_exit.txt'
            assert dl.value.path().read_text()=='Synthetic response'
            assert lesson.evaluate('document.documentElement.scrollWidth<=innerWidth')
        print('PASS lesson timers and synthetic exit downloads through',packs*3)
        lesson.goto((ROOT/'lessons/week_07/search.html').as_uri())
        assert lesson.evaluate('document.documentElement.scrollWidth<=innerWidth')
        probes=lesson.evaluate('''() => {
          const runs=[];
          for(let i=0;i<=32;i++){
            const field=document.querySelector('#target');
            field.value=i;field.dispatchEvent(new Event('input'));
            const step=document.querySelector('#step');
            for(let k=0;k<8 && !step.disabled;k++)step.click();
            if(!step.disabled)throw Error('Search failed to stop');
            runs.push([...document.querySelectorAll('article')].map(a=>[
              a.querySelector('.count').textContent,a.querySelector('p').textContent]));
          }
          return runs;
        }''')
        for target,(linear,binary) in enumerate(probes):
            found=target in range(4,29,4)
            index=target//4-1 if found else -1
            assert linear[0]=='Probes · '+str(index+1 if found else 7)
            depth=1 if target==16 else 2 if target in (8,24) else 3
            assert binary[0]=='Probes · '+str(depth)
            for _,message in (linear,binary):
                assert (f'Found {target} at index {index}.' if found else 'Target absent.') in message
        print('PASS search desk, 33 targets and mobile layout')
        lesson.goto((ROOT/'lessons/week_08/trace.html').as_uri())
        assert lesson.evaluate('document.documentElement.scrollWidth<=innerWidth')
        for n in range(5):
            lesson.locator('#length').select_option(str(n))
            for _ in range(n+1):lesson.locator('#next').click()
            expect(lesson.locator('#stack .row')).to_have_count(n+1)
            for k in range(n+1):
                lesson.locator('#next').click()
                expect(lesson.locator('#returns .row').last).to_contain_text('returns '+str([0,3,8,17,19][k]))
            expect(lesson.locator('#next')).to_be_disabled()
            expect(lesson.locator('#stack .row')).to_have_count(0)
            lesson.locator('#prev').click()
            expect(lesson.locator('#stack .row')).to_have_count(1)
            lesson.locator('#reset').click()
            expect(lesson.locator('#prev')).to_be_disabled()
        print('PASS prefix trace at all five lengths with back and reset')
        assert not errors,errors
        drills=browser.new_page(offline=True,viewport={'width':375,'height':780})
        drills.on('pageerror',lambda e:errors.append(str(e)))
        drills.goto((ROOT/'lessons/stage_02/drills.html').as_uri())
        expect(drills.locator('section:visible')).to_have_count(84)
        for index,size in enumerate([5,5,4,12,10,6],1):
            drills.locator('#topic').select_option(str(index))
            for mode in ['a','b','']:
                drills.locator('#round').select_option(mode)
                expect(drills.locator('article:visible')).to_have_count(size)
                expect(drills.locator('section:visible')).to_have_count(size if mode else size*2)
                if mode:expect(drills.locator('section.'+mode+':visible')).to_have_count(size)
                assert drills.evaluate('document.documentElement.scrollWidth<=innerWidth')
        drills.emulate_media(media='print')
        expect(drills.locator('section:visible')).to_have_count(12)
        expect(drills.locator('#round')).to_be_hidden()
        drills.emulate_media(media='screen')
        drills.locator('#reset').click()
        expect(drills.locator('#count')).to_have_text('84 exercises · 42 objectives')
        expect(drills.locator('section:visible')).to_have_count(84)
        assert not errors,errors
        print('PASS 84 practice exercises, 18 filter combinations, mobile and print')
        browser.close()
        print('PASS offline browser, navigation, due status, all decks, retakes, grade preservation, feedback escaping, distinct exams, JSON validation and backup, mobile fit')


if __name__=='__main__':
    main()
