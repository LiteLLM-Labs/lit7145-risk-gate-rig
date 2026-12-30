from litellm.llms.anthropic.probe import transform


def test_transform_adds_two():
    assert transform(1) == 3


def test_transform_at_zero():
    assert transform(0) == 2
