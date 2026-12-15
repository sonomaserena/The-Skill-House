# Bundled engine

`compiler/` is an unchanged copy of the Repository Compiler package from [sonomaserena/Repository-Compiler](https://github.com/sonomaserena/Repository-Compiler) at commit `80c9ac6bb2c29acea4520a40b78c0da47023b678` (version 0.1.0). The Repository-Compiler repository is the only place the engine is edited. This copy is never patched.

| File | Git blob ID (matches the source commit) |
| --- | --- |
| `__init__.py` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` |
| `__main__.py` | `eb53e2f31b2f703ad32ef64b8a41faa3e7d18e08` |
| `cli.py` | `eac4bebdd518a62a8508ea4471e6cdfef2b97985` |
| `common_place.py` | `fac2212f136f88047f4a372b02cfd00c030b6dfa` |
| `discovery.py` | `b9c22489510b35959fcaa956fe1f975c9e341c6a` |
| `records.py` | `50d625b2353dad4b540d72e4be52b2316a2dce9b` |
| `render.py` | `4be54be0e0089e5c03462d1a934725a06f2d191f` |
| `snapshot.py` | `f6a44d3ef5bfb069d1d732cd800e55459b6511a0` |

To confirm the copy, run `git hash-object` on each file. To update it, copy `compiler/*.py` from a newer commit of the source repository, replace this table and the commit above, and bump the plugin version in both manifests and in SKILL.md's metadata.

The engine needs Git, Python 3.11 or later, PyYAML and jsonschema (pinned upstream at 6.0.3 and 4.26.0). The compiler's tests, pilot report and GitHub Actions workflow stay in the source repository. No redistribution license has been assigned to the engine, so this plugin is for its owner's private use.
