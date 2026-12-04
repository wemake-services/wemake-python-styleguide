import ast
from collections.abc import Iterator
from typing import TypeAlias, cast

from wemake_python_styleguide.compat import nodes
from wemake_python_styleguide.logic.nodes import get_parent
from wemake_python_styleguide.logic.walk import get_closest_parent

_AnyFormattedString: TypeAlias = ast.JoinedStr | nodes.TemplateStr
_AnyPlaceholder: TypeAlias = ast.FormattedValue | nodes.Interpolation


def is_format_spec(node: _AnyFormattedString) -> bool:
    """Checks whether a formatted string is a format specifier of a value."""
    placeholder = get_parent(node)
    return (
        isinstance(placeholder, ast.FormattedValue | nodes.Interpolation)
        and placeholder.format_spec is node
    )


def has_format_string_conversion(component: ast.AST) -> bool:
    """Checks whether formatted string component has a conversion specifier."""
    formatted_component = (
        get_closest_parent(component, (ast.FormattedValue, nodes.Interpolation))
        or component
    )
    return (
        isinstance(
            formatted_component,
            (ast.FormattedValue, nodes.Interpolation),
        )
        and formatted_component.conversion != -1
    )


def formatted_string_parts(
    node: _AnyFormattedString,
) -> Iterator[ast.Constant | _AnyPlaceholder]:
    """Yields literal and formatted parts, including ones in format specs."""
    for part in node.values:
        if isinstance(part, ast.Constant):
            yield part
        else:
            # Any other part of a formatted string is a placeholder:
            placeholder = cast(_AnyPlaceholder, part)
            yield placeholder
            if isinstance(placeholder.format_spec, ast.JoinedStr):
                yield from formatted_string_parts(placeholder.format_spec)
