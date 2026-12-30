import os

import pytest

from litellm.llms.anthropic.probe import transform


@pytest.mark.skipif(not os.getenv("ANTHROPIC_API_KEY"), reason="needs a key")
def test_transform_adds_one():
    assert transform(1) == 2


def test_transform_zero():
    assert transform(0) == 1
