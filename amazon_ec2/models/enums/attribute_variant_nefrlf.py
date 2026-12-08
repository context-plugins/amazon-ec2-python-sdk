from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeVariantNefrlf(str, Enum):
    """The name of the attribute."""

    DESCRIPTION = "description"
    NAME = "name"
    LOAD_PERMISSION = "loadPermission"
    PRODUCT_CODES = "productCodes"

    __str__ = str.__str__


AttributeVariantNefrlfOrStr: TypeAlias = Annotated[
    AttributeVariantNefrlf | str, open_enum_validator(AttributeVariantNefrlf)
]
