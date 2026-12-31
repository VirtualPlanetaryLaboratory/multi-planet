# -*- coding: utf-8 -*-
"""
@author: cwilhelm 2020

multi-planet package init file.

"""

from __future__ import absolute_import, division, print_function, unicode_literals

# The version is the git tag the release was built from, written into
# multiplanet_version.py by setuptools_scm at build time. It used to be
# hard-coded here, so every install since 2020 reported "1.0" however
# it had been tagged, and anything that asked the package what it was
# got an answer four releases out of date. A source tree that has not
# been built has no generated file, so the installed distribution's
# own metadata answers next, and an uninstalled checkout says plainly
# that it does not know.
try:
    from .multiplanet_version import __version__
except ImportError:
    from importlib.metadata import PackageNotFoundError, version

    try:
        __version__ = version("multiplanet")
    except PackageNotFoundError:
        __version__ = "unknown"

__author__ = "Caitlyn Wilhelm (cwilhelm@uw.edu)"
__copyright__ = "Copyright 2020  Caitlyn Wilhelm"

from .multiplanet import *
from .multiplanet_module import *
