import ast
import itertools

from wemake_python_styleguide.types import ContextNodes


def is_literal(node: ast.AST) -> bool:
    """
    Checks for nodes that contains only constants.

    If the node contains only literals it will be evaluated.
    When node relies on some other names, it won't be evaluated.
    """
    try:
        ast.literal_eval(node)
    except ValueError:
        return False
    return True


def get_parent(node: ast.AST) -> ast.AST | None:
    """Returns the parent node or ``None`` if node has no parent."""
    return getattr(node, 'wps_parent', None)


def get_context(node: ast.AST) -> ContextNodes | None:
    """Returns the context or ``None`` if node has no context."""
    return getattr(node, 'wps_context', None)


def get_next_statement(
    parent: ast.AST | None,
    node: ast.stmt,
) -> ast.stmt | None:
    """Returns the next statement in the same body, wherever it is declared."""
    if parent is None:  # pragma: no cover
        return None
    for _field, field_value in ast.iter_fields(parent):
        if isinstance(field_value, list):
            following = _next_in_body(field_value, node)
            if following is not None:
                return following

    return None


def _next_in_body(body: list[ast.stmt], node: ast.stmt) -> ast.stmt | None:
    for prev, cur in itertools.pairwise(body):
        if prev is node:
            return cur
    return None
