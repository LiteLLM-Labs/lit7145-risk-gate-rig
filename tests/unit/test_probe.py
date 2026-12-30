from litellm.llms.anthropic.probe import transform


def test_transform_adds_one():
    assert transform(1) == 2


def test_step_zero():
    from litellm.llms.anthropic.big import step_0
    assert step_0(1) == 1
