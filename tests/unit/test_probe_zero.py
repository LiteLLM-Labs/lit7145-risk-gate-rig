from litellm.llms.anthropic.probe import transform


def test_transform_zero():
    assert transform(0) == 1
