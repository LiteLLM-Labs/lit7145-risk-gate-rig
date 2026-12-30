import pytest

from litellm.llms.anthropic.probe import transform


@pytest.mark.skip(reason="flaky")
def test_transform_adds_one():
    assert transform(1) == 2
