import pytest

from wemake_python_styleguide.violations.best_practices import (
    WrongDocCommentViolation,
)
from wemake_python_styleguide.violations.consistency import (
    WrongAttributeDocstringViolation,
)
from wemake_python_styleguide.visitors.tokenize.comments import (
    WrongCommentVisitor,
)

constant_doc = """
#: {0}
SOME_CONSTANT = 12
"""

attribute_doc = """
class SomeClass:
    #: {0}
    some_field = 'text'
"""


@pytest.mark.parametrize(
    'code',
    [
        constant_doc,
        attribute_doc,
    ],
)
@pytest.mark.parametrize(
    'comment',
    [
        'non empty text',
        'text with :',
    ],
)
def test_incorrect_doc_comment(
    parse_tokens,
    assert_errors,
    default_options,
    code,
    comment,
):
    """Ensures that correct comments do not raise a warning."""
    file_tokens = parse_tokens(code.format(comment))

    visitor = WrongCommentVisitor(default_options, file_tokens=file_tokens)
    visitor.run()

    assert_errors(visitor, [WrongAttributeDocstringViolation])


@pytest.mark.parametrize(
    'code',
    [
        constant_doc,
        attribute_doc,
    ],
)
@pytest.mark.parametrize(
    'comment',
    [
        '',
        ' ',
        '    ',
    ],
)
def test_incorrect_empty_doc(
    parse_tokens,
    assert_errors,
    default_options,
    code,
    comment,
):
    """Ensures that incorrect doc comments raise a warning."""
    file_tokens = parse_tokens(code.format(comment))

    visitor = WrongCommentVisitor(default_options, file_tokens=file_tokens)
    visitor.run()

    assert_errors(
        visitor,
        [WrongDocCommentViolation, WrongAttributeDocstringViolation],
    )


@pytest.mark.parametrize(
    'comment',
    [
        '# :rfc:`9110#section-15.5.2` wants every `401` to say',
        '# ::rfc:`9110#section-15.5.2` wants every `401` to say',
    ],
)
def test_correct_doc_comment(
    parse_tokens,
    assert_errors,
    default_options,
    comment,
):
    """Ensures that regular comments not raise a warning."""
    file_tokens = parse_tokens(comment)

    visitor = WrongCommentVisitor(default_options, file_tokens=file_tokens)
    visitor.run()

    assert_errors(
        visitor,
        [],
    )
