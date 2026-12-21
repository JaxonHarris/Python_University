"""Exercise each offline bank in a fresh browser with no stored records."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for stage, expected in [(1, 35), (2, 42), (3, 33), (4, 31), (5, 57)]:
            page = browser.new_page(offline=True, viewport={"width": 360, "height": 720})
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto((ROOT/f"lessons/stage_{stage:02}/drills.html").as_uri())
            cards = page.locator("article")
            total = {1: 50, 2: 42, 3: 45, 4: 50, 5: 100}[stage]
            assert cards.count() == total
            assert page.locator("#count").inner_text() == f"{total*2} exercises · {expected} objectives"
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            covered = set()
            for option in page.locator("#topic option").all()[1:]:
                topic = option.get_attribute("value")
                page.select_option("#topic", topic)
                selected = page.locator("article:visible")
                count = selected.count()
                assert count > 0
                obj = {card.get_attribute("data-objective") for card in selected.all()}
                assert all(o.startswith(topic+".") for o in obj)
                covered.update(obj)
                for k in ("a","b"):
                    page.select_option("#round", k)
                    assert page.locator("#count").inner_text() == f"{count} exercises · {len(obj)} objectives"
                    assert page.locator("section:visible").count() == count
                    assert page.locator("section."+k+":visible").count() == count
            assert len(covered) == expected
            page.emulate_media(media="print")
            assert page.locator("section:visible").count() == count
            assert not page.locator(".controls").is_visible()
            assert page.pdf().startswith(b"%PDF")
            page.emulate_media(media="screen")
            page.click("#reset")
            assert page.locator("section:visible").count() == 2*total
            assert not errors, errors
            page.close()
            print(f"Stage {stage} filters, mobile width, print selection and reset passed")
        browser.close()


if __name__ == "__main__":
    main()
