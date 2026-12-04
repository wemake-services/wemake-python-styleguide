import pytest

from wemake_python_styleguide.compat.constants import PY312
from wemake_python_styleguide.violations.best_practices import (
    WrongDocStringPlacementViolation,
)
from wemake_python_styleguide.visitors.ast.statements import (
    DocStringPlacementVisitor,
)

module_docstring = '{0}'

function_docstring = """
def some():
    {0}
"""

class_docstring = """
class Some:
    {0}
"""

module_attribute = """
first = 1
{0}
"""

annotated_module_attribute = """
first: int = 1
{0}
"""

class_attribute = """
class Some:
    'Class docs.'

    first = 1
    {0}
"""

dataclass_attribute = """
@dataclass
class Some:
    'Class docs.'

    first: int
    {0}
"""

dataclass_attribute_with_default = """
@dataclass
class Some:
    'Class docs.'

    first: int = 0
    {0}
"""

instance_attribute = """
class Some:
    def __init__(self):
        'Method docs.'
        self.first = 1
        {0}
"""

instance_attribute_in_new = """
class Some:
    def __new__(cls):
        'Method docs.'
        cls.first = 1
        {0}
"""

type_alias = pytest.param(
    """
    type Some = int
    {0}
    """,
    marks=pytest.mark.skipif(
        not PY312,
        reason='`type` aliases are only in Python 3.12+',
    ),
)

foreign_attribute = """
some.first = 1
{0}
"""

# A docstring goes after the attribute it documents, never before it.
before_module_attribute = """
'Module docs.'

{0}
first = 1
"""

before_class_attribute = """
class Some:
    'Class docs.'

    {0}
    first: int
"""

between_attributes = """
class Some:
    'Class docs.'

    first = 1
    'Documents first.'

    {0}
    second = 2
"""

instance_attribute_outside_constructor = """
class Some:
    def method(self):
        'Method docs.'
        self.first = 1
        {0}
"""

local_variable = """
def some():
    'Function docs.'
    first = 1
    {0}
"""

multiple_targets = """
first = second = 1
{0}
"""

inside_condition = """
def some(arg):
    'Function docs.'
    if arg:
        {0}
        return 1
    return 0
"""

after_call = """
def some():
    'Function docs.'
    print(1)
    {0}
"""

after_doc_string = """
def some():
    'Function docs.'
    {0}
"""

if_else_case1 = '''
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    Json: TypeAlias = (
        str | int | float | bool | list['Json'] | dict[str, 'Json'] | None
    )
else:
    Json: TypeAlias = Any
    """
    Recursive type alias for JSON data.
    """
'''

if_else_case2 = '''
from typing import TYPE_CHECKING

ITEM = 5
"""some docs"""

if TYPE_CHECKING:
    Json: TypeAlias = Any
    """
    Recursive type alias for JSON data.
    """
else:
    ...
'''

if_elif_case = '''
from typing import TYPE_CHECKING

if not TYPE_CHECKING:
    Json: Any
elif TYPE_CHECKING:
    Json: TypeAlias = Any
    """
    Recursive type alias for JSON data.
    """
'''

if_elif_else_case = '''
def solve():
    ...

item = 5

if item < 100:
    item = -1
    """some docs"""
elif item == 101:
    item = 1
    """some docs"""
else:
    item = 0
    """some docs"""
'''


@pytest.mark.parametrize(
    'code',
    [
        module_docstring,
        function_docstring,
        class_docstring,
        module_attribute,
        annotated_module_attribute,
        class_attribute,
        dataclass_attribute,
        dataclass_attribute_with_default,
        instance_attribute,
        instance_attribute_in_new,
        type_alias,
        if_else_case1,
        if_else_case2,
        if_elif_case,
        if_elif_else_case,
    ],
)
@pytest.mark.parametrize(
    'string_value',
    [
        '"Doc"',
        "'Doc'",
        '"""Doc"""',
        "'''Doc'''",
    ],
)
def test_documenting_string(
    assert_errors,
    parse_ast_tree,
    default_options,
    code,
    string_value,
):
    """Testing that strings documenting something are allowed."""
    tree = parse_ast_tree(code.format(string_value))

    visitor = DocStringPlacementVisitor(default_options, tree=tree)
    visitor.run()

    assert_errors(visitor, [])


@pytest.mark.parametrize(
    'code',
    [
        foreign_attribute,
        before_module_attribute,
        before_class_attribute,
        between_attributes,
        instance_attribute_outside_constructor,
        local_variable,
        multiple_targets,
        inside_condition,
        after_call,
        after_doc_string,
    ],
)
@pytest.mark.parametrize(
    'string_value',
    [
        '"Doc"',
        "'Doc'",
        '"""Doc"""',
        "'''Doc'''",
    ],
)
def test_string_documenting_nothing(
    assert_errors,
    parse_ast_tree,
    default_options,
    code,
    string_value,
):
    """Testing that strings documenting nothing are forbidden."""
    tree = parse_ast_tree(code.format(string_value))

    visitor = DocStringPlacementVisitor(default_options, tree=tree)
    visitor.run()

    assert_errors(visitor, [WrongDocStringPlacementViolation])
