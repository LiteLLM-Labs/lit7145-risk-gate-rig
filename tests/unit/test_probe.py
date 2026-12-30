import sys
import unittest

from litellm.llms.anthropic.probe import transform


@unittest.skipIf(sys.platform == "win32", "posix only")
def test_transform_adds_one():
    assert transform(1) == 2
