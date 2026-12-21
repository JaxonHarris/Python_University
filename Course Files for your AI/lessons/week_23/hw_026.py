"""HW-026 · Notice metadata review · 30 minutes, open-book
Due Tue Mar 30, 2027 by 11:59 p.m. CT.
Submit submissions/hw_026/hw_026.py with tests and reasoning in comments.

Use the synthetic parsed tables below. No actual package build or TOML
parsing. This exercise checks declarations only. Assume ordinary dicts,
nonempty string values and a list of field names for dynamic if supplied.
This is a small local policy, not a general packaging validator.
"""
import unittest

SAMPLE = {"name": "notice", "version": "1.2", "dynamic": ["version"]}
BUILD = {"requires": ["hatchling"], "build-backend": "hatchling.build"}


def issues(project, build):
    # TODO (12 min) Return a sorted list of unique issue labels.
    # "name"       name absent OR listed in dynamic
    # "version"    version is both supplied and dynamic, or neither
    # "backend"    build-backend absent from build
    # "requires"   build requirements list absent or empty
    # Report all issues together. Preserve inputs. Ignore unrelated keys.
    # Example: issues(SAMPLE, BUILD) returns ["version"].
    raise NotImplementedError


class MetadataTests(unittest.TestCase):
    # TODO (12 min) Check each valid version route, both invalid routes,
    # dynamic name, missing build settings, an empty requirements list,
    # ordering and unchanged inputs.
    def test_pending(self):
        self.fail("Write independent tests")


# TODO (6 min) In comments explain which tool coordinates a build,
# which produces the wheel and how you would verify a dynamic version.
# Give a reason to keep a runtime dependency out of build requirements.

if __name__ == "__main__":
    unittest.main()
