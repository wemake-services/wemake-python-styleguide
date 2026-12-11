import pytest

from wemake_python_styleguide.violations.best_practices import (
    ConstantBooleanViolation,
)
from wemake_python_styleguide.visitors.ast.operators import (
    UselessOperatorsVisitor,
)


@pytest.mark.parametrize(
    'expression',
    [
        # `and` with True and False
        'True and False',
        'False and True',
        # `and` with both True
        'True and True',
        # `or` with True and False
        'True or False',
        'False or True',
        # `or` with both False
        'False or False',
        # `or` with both True
        'True or True',
        # Chained `and`
        'True and False and True',
        'False and True and False',
        # Chained `or`
        'True or False or True',
        'False or True or False',
    ],
)
def test_constant_bool_always_evaluates(
    assert_errors,
    parse_ast_tree,
    expression,
    default_options,
):
    """Testing that boolean operations that always evaluate are flagged."""
    tree = parse_ast_tree(expression)

    visitor = UselessOperatorsVisitor(default_options, tree=tree)
    visitor.run()

    assert_errors(visitor, [ConstantBooleanViolation])
