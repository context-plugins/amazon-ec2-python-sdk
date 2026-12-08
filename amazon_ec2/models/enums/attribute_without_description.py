from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeWithoutDescription(str, Enum):
    """The attribute."""

    LOAD_PERMISSION = "loadPermission"

    __str__ = str.__str__


AttributeWithoutDescriptionOrStr: TypeAlias = Annotated[
    AttributeWithoutDescription | str, open_enum_validator(AttributeWithoutDescription)
]
