from inflection import pluralize, singularize


def test_regular_fe_endings():
    for noun in ('safe', 'Cafe', 'bank_safe', 'sidewalk_cafe'):
        assert pluralize(noun) == noun + 's'
        assert singularize(noun + 's') == noun
    assert pluralize('knife') == 'knives'


def test_regular_ie_endings():
    for noun in ('cookie', 'Brownie', 'pie', 'apple_pie', 'fortune_cookie'):
        assert singularize(noun + 's') == noun
    assert singularize('copies') == 'copy'
    assert singularize('categories') == 'category'
