# W2 · Which build did we approve?

After [L069](../week_23/class_069.html) · Objectives 1.3 and 1.4 · 90 minutes

Meridian wants an internal preview of a branch notice formatter. A public release needs a separate decision. Can you trace a single file from its source to its intended destination?

Work offline. All files, digests and approvals below are fictional. Keep build, signing and publishing commands on paper. Only the Python demonstration runs. It uses in-memory records. Keep your notes.

## 1 · Draw the build boundary (20 minutes)

Assume a directory with `pyproject.toml`, `LICENSE`, `README.md` and `src/meridian_notice/__init__.py`. The module exports a function that formats a branch name. Here is a complete starting declaration.

```toml
[build-system]
requires = ["hatchling>=1.27"]
build-backend = "hatchling.build"

[project]
name = "meridian-notice"
version = "1.2.0"
requires-python = ">=3.12"
readme = "README.md"
license = "MIT"
license-files = ["LICENSE"]
dependencies = []

[tool.hatch.build.targets.wheel]
packages = ["src/meridian_notice"]
```

On paper, follow `python -m build`. The frontend normally prepares an isolated build environment, installs build requirements, asks the backend for a source distribution and builds a wheel from the unpacked source distribution. Missing build inputs can surface at this last step even if a wheel built directly from the checkout succeeds.

- PEP 518 introduced the build requirements table. PEP 517 defines how the frontend calls backend hooks such as `build_sdist` and `build_wheel`. Hatchling implements those hooks. Isolation alone does not pin the backend or guarantee identical outputs.
- PEP 621 standardizes the project metadata. Static fields are promises the backend must respect. To delegate version selection, remove the static version, declare `dynamic = ["version"]` and configure a backend version source. Ensure the source reaches the sdist. Inspect the resolved Version in both outputs.
- PEP 639 defines the modern license expression and license file fields. Compare the expression, actual texts and reviewer’s scope. Escalate discrepancies before release.

**Your turn.** Write a revised declaration for 1.2.1 with fictional runtime dependency `notice-layout>=2,<3`. Circle what the build needs before importing its backend. Explain why finding Hatchling in a build log tells you little about the runtime installation. For a separate dynamic variant, explain how you would detect a missing version file.

## 2 · Inspect the files (25 minutes)

A source distribution carries inputs for building. A wheel contains files ready for installation, saving a build on the target. Even a pure Python project can produce a wheel.

| Inspect | Question |
|---|---|
| sdist `PKG-INFO` and tree | Do the declared version, package sources, build configuration and referenced files travel together? |
| wheel `.dist-info/METADATA` | Do Version, Requires-Python, Requires-Dist, License-Expression and License-File match the review? |
| `WHEEL` and filename | Do the compatibility tags agree with the actual payload and target? |
| `RECORD` and archive listing | Are expected files present and inventoried? Verify recorded sizes and hashes where required. Check for unexpected files too. |

In `meridian_notice-1.2.0-py3-none-any.whl` the last three fields indicate Python 3, no specific Python ABI and any platform. Requires-Python still applies. A required CPython 3.12 Linux x86-64 extension would contradict this portability claim. An alternative tag such as `cp312-cp312-manylinux_2_28_x86_64` requires a suitable interpreter, ABI and platform including compatible glibc. Confirm that the target accepts the tag.

`Root-Is-Purelib: true` routes root files to the pure Python installation directory. False selects the platform-specific directory. The wheel’s `.data` tree can route additional files to either. Mixed destinations alone do not prove an error. A correct installation path cannot make a Linux extension load on macOS.

**Inspect candidate R.** The revision you requested is 1.2.1. The rights reviewer approved only the original Python code and MIT text. These are excerpts. Treat only explicitly missing files as absent.

```text
sdist     meridian_notice-1.2.1.tar.gz
          PKG-INFO Version 1.2.1, License-Expression MIT
          README.md, LICENSE, pyproject.toml, src/meridian_notice/__init__.py
wheel     meridian_notice-1.2.1-py3-none-any.whl
          WHEEL Tag py3-none-any, Root-Is-Purelib true
          METADATA Version 1.2.1, Requires-Python >=3.12
          Requires-Dist notice-layout>=2,<3
          License-Expression MIT, License-File LICENSE
          .dist-info/licenses/LICENSE explicitly missing
          meridian_notice/__init__.py imports _fast unconditionally
          meridian_notice/_fast.cpython-312-x86_64-linux-gnu.so
          RECORD lists both module files
```

Compare a CPython 3.12 Linux x86-64 branch and a CPython 3.13 macOS ARM64 branch. List independent reasons to stop. Which conclusions would still hold if a Linux smoke test passed? Describe two possible ways to handle the extension and the approvals each would require.

## 3 · Follow the bytes (20 minutes)

Assume an independent verifier already validated the signature and reported the signer and subject digest. This small gate compares that report with the reviewed build. It cannot verify a signature. Predict both results before running.

```python
from hashlib import sha256

def gate(payload, tested, signed, identity, destination):
    actual = sha256(payload).hexdigest()
    return (actual == tested == signed
            and identity == "notice/release"
            and destination == "preview")

sample = b"fictional wheel A"
approved = sha256(sample).hexdigest()
print(gate(sample, approved, approved, "notice/release", "preview"))
print(gate(sample + b"!", approved, approved, "notice/release", "preview"))
```

The first call accepts the evidence. Appending one byte breaks the digest match even if the filename stays unchanged. Try changing only the destination. What other checks would a real release need before calling this gate?

## 4 · Write a release record (25 minutes)

Sketch a pipeline with these checkpoints. No real account, key, build or upload is involved.

1. Record the reviewed revision, build inputs and exact tools. Build once. Inspect both artifacts. On paper, `python -m twine check <sdist> <wheel>` checks description rendering. It leaves runtime, rights and signature checks to other steps.
2. Test the exact artifacts in clean targets. Record their individual digests and results. A wheel rebuilt during a retry needs its own evidence.
3. Have an approved signing workflow sign an attestation for each distribution. Record the artifact digest, verified signer identity and statement type. Link build provenance to the source revision and workflow. Verify signatures, identity and subject against policy. A publishing attestation alone says little about tests.
4. For a private preview, map `twine upload --repository preview <approved-file>` to the preconfigured private endpoint. Assume it stores verified attestations in a separate internal ledger. For an independently authorized public release, map `twine upload --repository pypi --attestations <approved-file>` to PyPI with the associated supported attestation. Twine transports the evidence. Signing happens earlier. Record the resulting digest and compare it with the approval before closing the release.

**Transfer case.** Assume R was replaced by a pure Python rebuild with all rights issues resolved. Digest labels stand for distinct verified SHA-256 values. Reviewed revision N7 requires signer `notice/release`. Only the preview destination has approval. Decide each row independently, including any evidence to request next.

| File | Actual | Tested | Valid signature covers | Verified signer | Revision | Destination |
|---|---|---|---|---|---|---|
| sdist | S1 | S1 | S1 | notice/release | N7 | preview |
| wheel | W2 | W1 | W2 | notice/release | N7 | preview |
| wheel | W3 | W3 | W3 | notice/fork | N7 | preview |
| wheel | W4 | W4 | W4 | notice/release | N6 | preview |
| wheel | W5 | W5 | W5 | notice/release | N7 | pypi |

Meridian releases the pair together. Write your revised TOML, artifact findings, three gate predictions and a five-row decision record. End with one sentence stating whether the pair may ship and what would change your decision. Then compare with the answer notes.

### References

Use the [Pack 23 shelf](../week_23/README.md) for build hooks, wheel fields and tags. See [PEP 639](https://peps.python.org/pep-0639/) for license fields, [Twine upload](https://twine.readthedocs.io/en/stable/#twine-upload) for destination and attestation options and [PyPI attestations](https://docs.pypi.org/attestations/) for identity binding. Return to the [workshops](README.md).
