"""The package reports the version it was built from, not a literal.

``__version__`` was hard-coded to "1.0" from 2020 onward while
setuptools_scm wrote the real version into ``multiplanet_version.py``,
which nothing imported. Every install therefore answered "1.0" however
it had been tagged. The assertions below hold whether or not the tree
has been built: an installed package answers with its tag, an
unbuilt-and-uninstalled checkout answers "unknown", and neither is the
stale literal.
"""

import multiplanet


def test_the_version_is_not_the_hard_coded_literal():
    assert multiplanet.__version__ != "1.0"


def test_the_version_is_a_non_empty_string():
    assert isinstance(multiplanet.__version__, str)
    assert multiplanet.__version__.strip()
