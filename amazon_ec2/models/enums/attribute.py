from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Attribute(str, Enum):
    """The AFI attribute."""

    DESCRIPTION = "description"
    NAME = "name"
    LOAD_PERMISSION = "loadPermission"
    PRODUCT_CODES = "productCodes"

    __str__ = str.__str__


AttributeOrStr: TypeAlias = Annotated[Attribute | str, open_enum_validator(Attribute)]
