"""Check your Week 20 lab. From the course folder run:

    python3 lessons/week_20/check_lab_week_20.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(20, "Meridian stock updates")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqlVm1vmzAQ/isWXwoSRUnUSlulfJi6dtq0pdLWbR9CVDlwSWgdYD6Ttar477szIaGEpC8j"
    "CsL2+Z7nzo/PfnQwK3QEzplwkmWeaSNuMUtD+q2bKpvPk3Te6CnSxBhAw12Rkojih8miu2vq"
    "QrceDLh5LhG8szAV9MQwEwjmZ+4iqFndyw+3A2QXYigeQ0euZKLkVEFIrN6VLUPiQ2ZrVsEc"
    "zFf6BG29Bknseh7zqhGjBUR3N5FUyhr4wsC98QUaaQr0RZQVqWly+ZuYRYVDcYFm5+jWuL5Q"
    "sAI1DJ3Po8ur0PGERDKGtOGAHw1YKEMs88Lc2MDcNewmUn8TjNeKr8K9+FNI5VaOfOHWfEdZ"
    "Ct6hGU2EdiptsOWh2QpSl+MJNESZjtHzRb9hT8GnHFbTZNybNAzuc4gMxGRT50gks3W2xXAo"
    "Br0TAQqBhn9/+D76PPoUOgf4WMDAJj2VS/A3AN6zk0gY3wBRzsGlKGahUwnsseJS0uI1ZcKK"
    "vZlSfmLckecs01XqRJKKcc8Xp/Y/aS265dGQG2+jIC6WObp7FsLndNQa3GGzlIqQlxB375cG"
    "UugQgC9OesTr3a4jXMgcOqOKpZE2qPGE1FJW8trVzalPy5WZBWhu9ctXRM4IFOfJYNBJbSrj"
    "m5VUBXRn3Q5Zgsd9Sjn9r3VBBC8lSYikGfSY2UnotBltdzEWUy5ErnU1tG+vZfzKxbM+ygNB"
    "5bRrQa/g2XU7arnuD8qjtSb6A+/l896/53mWzsF5tNVqmVi7unpf3Bstz9numfJtw9NAi2Y1"
    "2x3g0/q1sW2TFr3yiJLY8944/bSaf9p0wJrhQmslszujz2na6T7u7jakNBrYlYp9dsxJi51u"
    "rDztyHhix1/jk9V9z18kjOclzpEP+dUl8Pa59l0mSLvuF4v5QutMd02qzrLNGljf+4/KtUu7"
    "db78uBp9pAMi7nbecGqLF3klZTqsL6Rwx48Ol3u+k2xvFkGjRrMxpQkUm2wOWdKUkGlMmhAy"
    "iiCnc8InqBwkH0lFTsUI0N4cqCmN4AOKPRVEm1G3npwJFcP9JDaleR+PjYHgRIh5siJg2niW"
    "3h1AjoLKaVX538TA1vR96H91ls6FNUGLCLzBCfcBLRUuFW9C3ZbrfdApzKXhaKtyPc0yBTKl"
    "1kxl0lRs0Gi6uf0nlbrI7iMiaeFvq7tItfCNtIPUKgEtsCCVIL4Iv1Ejg1YZfEJh281qNNlT"
    "MdLVRD+YBYVf3YJqjk8oNDxPykn5D2qmsKs="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Read the count", ["read_count"]),
    ("Part 2 · The put handler", ["put_stock"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("StockTests", "test_pending", at_least=5)

lab.part("Part 4 · Evidence and explanation")
lab.tests_run()
lab.text("EXCEPTION_ORDER", "explain why the exception order matters", low=1, high=3)
lab.text("FORMATTER_LIMIT", "explain why assertLogs cannot test a custom formatter", low=1, high=3)

lab.finish()
