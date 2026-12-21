"""Skip checks that need private course material when it is not in this checkout.

The repository includes instructor material such as answer keys (instructor/)
and lesson sources (lessons/src/), so every check runs on a full checkout. The
student release ZIP (see tools/RELEASE.md) leaves them out, so in a student copy
checks that read them are skipped with a reason.

A check is skipped only when the whole private folder is absent. If the folder
exists and a file inside it is missing, the check still fails as before.

The repository itself ships some lesson sources (the deep-format lessons and the
quiz specs), so lessons/src/ can exist in a checkout that has no private
material. Without instructor/, any other lesson source that is missing is
treated as private material too.
"""
from contextlib import contextmanager
from functools import wraps
from pathlib import Path
from unittest import SkipTest, TestCase

ROOT = Path(__file__).resolve().parent.parent
PRIVATE = {
    ROOT/'instructor': 'instructor/ is absent: answer keys stay in the private release ZIP',
    ROOT/'lessons/src': 'lessons/src/ is absent: lesson sources stay in the private release ZIP',
}


def missing_private(path):
    """Return the skip reason if path is inside an absent private folder."""
    path = Path(path)
    if not path.is_absolute():
        path = ROOT/path
    for folder, reason in PRIVATE.items():
        if path.is_relative_to(folder) and not folder.is_dir():
            return reason
    if (path.is_relative_to(ROOT/'lessons/src') and not (ROOT/'instructor').is_dir()
            and not path.exists()):
        return 'lessons/src/ holds only the shipped sources: the rest stay in the private release ZIP'
    return None


def require(*paths):
    """Skip now if any of these paths is inside an absent private folder."""
    for path in paths:
        reason = missing_private(path)
        if reason:
            raise SkipTest(reason)


def _skip_if_private(error):
    reason = error.filename and missing_private(error.filename)
    if reason:
        raise SkipTest(reason) from error


def _guard(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except FileNotFoundError as error:
            _skip_if_private(error)
            raise
    return wrapper


@contextmanager
def _sub_test(self, *args, **params):
    # A subtest records its own errors, so convert them inside it: only that
    # subtest is skipped and the public subtests around it still run.
    with TestCase.subTest(self, *args, **params):
        try:
            yield
        except FileNotFoundError as error:
            _skip_if_private(error)
            raise


def needs_private_material(cls):
    """Class decorator: turn a missing private file into a skip, not an error."""
    cls.subTest = _sub_test
    if 'setUpClass' in vars(cls):
        cls.setUpClass = classmethod(_guard(vars(cls)['setUpClass'].__func__))
    for name, value in list(vars(cls).items()):
        if (name.startswith('test') or name == 'setUp') and callable(value):
            setattr(cls, name, _guard(value))
    return cls
