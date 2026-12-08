from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultVisibility(str, Enum):
    """The default visibility setting for managed resources. A value of hidden indicates that managed resources are not
    included in Describe operation responses by default. A value of visible indicates that managed resources are
    included by default."""

    HIDDEN = "hidden"
    VISIBLE = "visible"

    __str__ = str.__str__


DefaultVisibilityOrStr: TypeAlias = Annotated[DefaultVisibility | str, open_enum_validator(DefaultVisibility)]
