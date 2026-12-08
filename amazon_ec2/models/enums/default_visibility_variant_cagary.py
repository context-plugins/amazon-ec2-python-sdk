from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultVisibilityVariantCagary(str, Enum):
    """The default visibility setting for managed resources. Valid values: hidden | visible."""

    HIDDEN = "hidden"
    VISIBLE = "visible"

    __str__ = str.__str__


DefaultVisibilityVariantCagaryOrStr: TypeAlias = Annotated[
    DefaultVisibilityVariantCagary | str, open_enum_validator(DefaultVisibilityVariantCagary)
]
