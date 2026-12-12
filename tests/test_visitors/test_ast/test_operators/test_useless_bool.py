import pytest

from wemake_python_styleguide.violations.consistency import (
    MeaninglessBooleanOperationViolation,
)
from wemake_python_styleguide.visitors.ast.operators import (
    UselessOperatorsVisitor,
)


@pytest.mark.parametrize(
    'expression',
    [
        # containing constants only
        '2 and -2',
        'True and 0 and "py"',
        'False or 2 or "py"',
        # boolean constants only: these always evaluate
        # to a single constant and are covered by this rule
        'True and False',
        'False and True',
        'True and True',
        'True or False',
        'False or True',
        'False or False',
        'True or True',
        'True and False and True',
        'False and True and False',
        'True or False or True',
        'False or True or False',
        # `and` containing at least one constant
        'value and True',
        'value1 and 4 and value2 and "py" and True',
        # `or` containing everythhing after constant
        'value or False or True',
        'value1 or True or value2 or False or False',
        'value1 or 0 or value2',
        'value or "py" or 4',
        # `and`/`or` operators containing a duplicate name
        # with identical unary operations
        'value and value and value',
        'value or value or value',
        'value1 and value2 and value1',
        'value2 or value1 or value1',
        'value or --value',
        '~value or value or ~value',
        # `and`/`or` operators containing a name and its negation:
        # these always evaluate to the same boolean value
        'value or not value',
        'not value or value',
        'value and not value',
        'not value and value',
        'not value and not not value',
        'value1 or value2 or not value1',
        'value1 and not value1 and value2',
        # complex expression containing one of the cases listed above
        '(value1 and value2) or (1 and 2)',
    ],
)
def test_useless_bool(
    assert_errors,
    parse_ast_tree,
    expression,
    default_options,
):
    """Testing that some bool operations are useless."""
    tree = parse_ast_tree(expression)

    visitor = UselessOperatorsVisitor(default_options, tree=tree)
    visitor.run()

    assert_errors(visitor, [MeaninglessBooleanOperationViolation])


@pytest.mark.parametrize(
    'expression',
    [
        'value or True',
        'value or False',
        'value or 0',
        'value or -value or ~value',
        'value or not other_value',
        'value and not other_value',
        'not value or not other_value',
        'value1 or value2 or value3',
        'value1 or value2 or 4',
        'value1 and value2 and value3',
        '(value1 and value2) or (value3 and value4)',
    ],
)
def test_useful_bool(
    assert_errors,
    parse_ast_tree,
    expression,
    default_options,
):
    """Testing that all bool operations are useful."""
    tree = parse_ast_tree(expression)

    visitor = UselessOperatorsVisitor(default_options, tree=tree)
    visitor.run()

    assert_errors(visitor, [])
