"""Check your Week 26 lab. From the course folder run:

    python3 lessons/week_26/check_lab_week_26.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(26, "Meridian formatter factory")

PROBE = '''
def _render():
    try:
        value = Broken().render("B7")
    except Exception as error:
        return type(error).__name__
    return "ok" if isinstance(value, str) else "returned %r" % (value,)
'''


# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVl1vmzAU/SsWT6RC/IBKfWinSJs2dVXX7aVEkYFLYmFsZptFqOp/3zUfiRNDlkbjyZh7"
    "zzk+vvj6LdCyURkEtyRgVS2VIY1gxoA2iUhExqnW5Bk2TBvVvuCsDsfvsX39RDUsbhNB8Mmh"
    "IBrMzzrUwItx1j72PU4xNOqHFS2B3BEBu3VBK8bbcGHZRhCLvpaNqRukO8XqJT1xykTo4JbQ"
    "3iVBbaeTwI0fQRWIHFSXEpFM5nAaZB8FplGi+zwKOnD+2KImn/Pp2/2Xx//DGTd1jfELl7vj"
    "Q3pQZvm7oTzcOxge1hsPTElAU3yNyDC4EGZcwgTM/UMHc7I5hlVMbLy9qWhu9/V15Zv3QPMN"
    "+OaldnravPWaYaWt1x6LyxZTdEzkfcxZ22x0hNIcTwqmtEG9rhWjIBcpkyK/IGxP+EU/ShN2"
    "6NGQvvi3sqP4le953tScZdTAzC/xXbENE+POuibnoEvf4xqTXMd2zGxdcc+UadDhL8obWCol"
    "1SnAQGu2Q4lfwHngnbQtNG0NR5U5wGApjsvzjWHiD+Us92y5ckHLqjatv6BLFjPD+IKrOkN4"
    "n2oQzsFyNc9XaCdpXEOn/mamJaeGSeFZKO3mRiRtGM9nDmz3F5+wTTMDV9fe3II6PeEe3Jfy"
    "mXEeDuI/omOiGk+4sBIt+OLiCj7koT++94VUO6rymX/adl4p5g9H3aRdIJ6SGdcRuYmwndgU"
    "HN4oxJ+qJd10TSb2MYYcPwXB4x4Yq6Af+KYvqT5qj8+Dkn4DAL8mwagPJ5Yf2g6/afWAi3hc"
    "cI+YCOQIrLUa7zSvb4GgVXe7ObrExO4VwyZwmgK3YYcSvyVmJwnuT0XxvqN0X6Q5KwrANmlI"
    "n22TG6xVS+YkB6v3iJwl71voLDcT2lCRgSZUQd9YpeAtSVti1x+RArdqS4BmW4JQcLWOfVuZ"
    "lULJPsbuJSko4ygLe2IJUGuCv9nQSrs6uFrJcI7P6kg5FSWRilRMa/TOiul1NKIUcieIBded"
    "vutFjGfh+aqwY4Zc1gEs05oq647q8fDD1fzDeTDL3ggFKBCs+e1Oqlwjqy2C7rQjWynLM+Sr"
    "97+thcMc"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The formatter family", ["new_family"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("RegistryTests", "test_pending", at_least=5)

lab.part("Part 3 · Interface notes")
lab.tests_run()
if lab.untouched("Renderer") or lab.untouched("Broken"):
    lab.todo("Renderer and Broken are not written yet")
else:
    probe = lab.run(main=False, setup=PROBE, calls=["isinstance(Broken(), Renderer)",
                                                    "isinstance(object(), Renderer)", "_render()"])
    if lab.loaded(probe, "your sketch"):
        lab.returns(probe.calls[0], True, "Broken passes the runtime presence check",
                    "Decorate Renderer with @runtime_checkable and give Broken a render attribute.")
        lab.returns(probe.calls[1], False, "a plain object is not a Renderer",
                    "Declare render(self, code: str) -> str inside the protocol.")
        result = probe.calls[2]
        lab.check(result.ok and result.value != "ok", "Broken().render(\"B7\") fails the contract (%s)"
                  % (result.value if result.ok else result.error),
                  "Give Broken.render a different signature or a result that is not a str.")
lab.text(
    "HOOK_OR_DECORATOR",
    "explain when a subclass hook or a class decorator fits",
    low=2,
    high=4,
)
lab.text("APPROVER", "say who approves new implementations", low=1, high=2)

lab.finish()
