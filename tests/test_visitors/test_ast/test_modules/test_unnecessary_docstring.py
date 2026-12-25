import pytest

from wemake_python_styleguide.violations.refactoring import (
    UnnecessaryDocstringViolation,
)
from wemake_python_styleguide.visitors.ast.modules import ModuleConstantsVisitor

private_constant = '_CONST = 1'
private_typed_constant = '_CONST: Final = 1'
public_constant = 'CONST = 1'
private_variable = '_some_variable = 1'

with_docstring = """
{0}
'''Some docs.'''
"""

with_comment = """
# Some docs.
{0}
"""

inside_function = """
def some():
    {0}
    '''Some docs.'''
"""

inside_if = """
if some_condition:
    {0}
    '''Some docs.'''
"""

inside_class = """
class Some:
    {0}
    '''Some docs.'''
"""


@pytest.mark.parametrize(
    'code',
    [with_docstring, inside_function, inside_if, inside_class],
)
@pytest.mark.parametrize(
    'assignment',
    [private_constant, private_typed_constant, private_variable],
)
def test_private_constant_docstring(
    assert_errors,
    parse_ast_tree,
    default_options,
    code,
    assignment,
):
    """Ensures private constants cannot be documented with docstrings."""
    tree = parse_ast_tree(code.format(assignment))

    visitor = ModuleConstantsVisitor(default_options, tree=tree)
    visitor.run()

    assert_errors(visitor, [UnnecessaryDocstringViolation])


@pytest.mark.parametrize(
    'code',
    [
        with_docstring.format(public_constant),
        with_comment.format(private_constant),
        private_constant,
    ],
)
def test_allowed_cases(
    assert_errors,
    parse_ast_tree,
    default_options,
    code,
):
    """Ensures allowed documentation styles do not trigger the rule."""
    tree = parse_ast_tree(code)

    visitor = ModuleConstantsVisitor(default_options, tree=tree)
    visitor.run()

    assert_errors(visitor, [])
