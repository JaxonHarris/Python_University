"""Exercise every timed pack quiz page offline with synthetic answers."""
import json
from pathlib import Path
import sys

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def answer(part):
    if part.get('explain'):
        return 'Synthetic explanation'
    if part['check'] == 'patterns':
        return part['sample']
    if part['check'] == 'set':
        return ', '.join(reversed(part['accept']))
    if part['check'] == 'tokens':
        return part['accept'][0].replace(' ', '\n')
    return part['accept'][0]


def exercise(page, spec):
    questions = [q for s in spec['sections'] for q in s['questions']]
    auto = sum(any(not p.get('explain') for p in q['parts']) for q in questions)
    expect(page.locator('#paper')).to_be_hidden()
    page.locator('#startQuiz').click()
    expect(page.locator('#paper')).to_be_visible()
    for q in questions:
        for i, part in enumerate(q['parts']):
            page.locator(f'#{q["id"]}_{i}').fill(answer(part))
    page.clock.fast_forward(60000)
    assert page.locator('#clock').inner_text().startswith(f'{spec.get("minutes", 30) - 1:02}')
    page.locator('#finish').click()
    page.locator('#lockNow').click()
    bad = [m.evaluate('e => e.closest(".question").id + " part " + e.dataset.mark') for m in page.locator('.mark.bad').all()]
    assert not bad, (spec['pack'], bad)
    expect(page.locator('#scoreLine')).to_contain_text(f'Results (checked automatically): {auto} / {auto}')
    for button in page.locator('.selfmark button[data-points="1"]').all():
        button.click()
    expect(page.locator('#scoreLine')).to_contain_text('(100%)')
    with page.expect_download() as download:
        page.locator('#saveAnswers').click()
    assert download.value.suggested_filename == f'quiz_week_{spec["pack"]:02}_answers.md'
    assert page.locator('#Q1_0').evaluate('e => e.readOnly')


def main(executable=None):
    specs = sorted((ROOT / 'lessons/src').glob('quiz_*.json'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(**({'executable_path': executable} if executable else {}))
        for path in specs:
            spec = json.loads(path.read_text())
            page = browser.new_page(offline=True, viewport={'width': 375, 'height': 780})
            page.set_default_timeout(3000)
            page.clock.install()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto((ROOT / f'lessons/week_{spec["pack"]:02}/quiz_week_{spec["pack"]:02}.html').as_uri())
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), path
            exercise(page, spec)
            late = browser.new_page(offline=True)
            late.clock.install()
            late.goto(page.url)
            late.locator('#startQuiz').click()
            late.clock.fast_forward(spec.get('minutes', 30) * 60000 + 2000)
            expect(late.locator('#status')).to_contain_text('Time is up')
            expect(late.locator('#results')).to_be_visible()
            assert not errors, (path, errors)
            page.close()
            late.close()
        browser.close()
    print('PASS', len(specs), 'timed quiz pages')


if __name__ == '__main__':
    main(*sys.argv[1:])
