"""Check your Week 23 lab. From the course folder run:

    python3 lessons/week_23/check_lab_week_23.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(23, "Meridian release evidence")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqdVU1r4zAQ/SuDTg44gbTdHgo9lS4sLD3sdk9xWGR7kghkySvJSUPpf98Z2c530g8fjK2P"
    "9968mZFehbeNK1DcgVBVbV2AxqgQ0IfMZGbmbAWFrdfQTZaINf9vJhfSL7TK+3m/kFffbnm2"
    "0NJ7+IUapcdnwvNJjzzi3wcaHtxlBugpcQYew5868ahn/Sg//D+SRYF1wBLu4TXJRL2+zkQK"
    "mTDWYPslzToTgxRotqivx1ft6M7nSpm/sipvb2jZ2wG8kRUSdCYqWQ/HQ4IfMvKQQEerhc7E"
    "wfpSzUk/7WiDTfJMLMeEO1rgSzuXDNiBPjJnVzGuFJjp/omwU8i1ze+7nSkE13gK8P7ZNbgb"
    "vsPQOANJlGjdVm8LkO4K2qBwvMoEdEZqBn/NxM8fD49Pvx8z8banjJPxN8i5P+O79+jC479G"
    "6iSu6i26GUZru/fG29atQbqFOXo+lKBjjdaV6I5E2rBAFzMnjcGX4dXF3DksCMbT+kmMjtMy"
    "6Bzk74hGvlJOSNNgut2Z48w6LpG++pOkA0v3C5SVn3XQ4VLh6tzOS6ZNem2TTLS5zsSUq32n"
    "HCbTwfQS+1neLrpjz01ToVPF+6XRBbZ1ta/m8WD6uTB346E+d3aJRpoCOdzpscJKvWB5pO+g"
    "ndsajUVxUKifCYlBT0RDmjdyg3RzDGekFrbKlXlf7aaAY8YPdeaSz8COkgr1hXtn7wj4LrVH"
    "7qe6ybUq9tt/ZHXZHgHvBk5Mn8zdxoeShCgjg7Kmbe2+ZPmbNKHx3am9m2D+v+ggVnVYf7wY"
    "T+WKUYlIMJ6nG2/yKlg1332799RocyzyYi1z1LyEB+6A37BSYQES8kbpEqhPcnS8tPEYYeNS"
    "MX0j7y8QxDNtj6HVfscXhgdP1yldefkaZkpj664ydRM83dDFQpo5lnuk7e53abu2PkksoZuF"
    "MSgPxgYa2mYJanL6K5yxUc8wxjm2la4vVWvcEHeJ+wpf320nKXGJjkyVSiszhzgNMoClANPO"
    "9a9wxvo8SWgsFNKUqpS0EOZqSW9pIG4ArXw4TTd9+w8uJA9y"
)

lab.check_functions(CHECKS, [
    ("Part 1 · Wheel tags", ["tags"]),
    ("Part 2 · The review", ["review"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("ReleaseTests", "test_pending", at_least=5)

lab.part("Part 4 · Decision record")
lab.tests_run()
lab.matches(
    "CANDIDATE_RESULTS",
    [
        ("desk-1-py3-none-any.whl", []),
        ("desk-2-cp312-cp312-win_amd64.whl", ["digest"]),
        ("desk-3-py3-none-linux_x86_64.whl", ["destination", "license", "provenance", "target"]),
    ],
    "record review(CANDIDATES, ACCEPTED)",
    "Run review on the supplied data and copy the list it returns.",
)
lab.entries("DECISIONS", "write the decision for each candidate", 3)
lab.text("CHECK_LIMITS", "explain the limits of digest and path checks", low=2, high=4)
lab.text(
    "REBUILD_EVIDENCE",
    "name a reviewer and the evidence needed after a rebuild",
    low=1,
    high=3,
)
lab.text("PATH_COMPARISON", "compare the internal and public release paths", low=2, high=4)

lab.finish()
