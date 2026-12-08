from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProductCodeType(str, Enum):
    """The type of product code."""

    DEVPAY = "devpay"
    MARKETPLACE = "marketplace"

    __str__ = str.__str__


ProductCodeTypeOrStr: TypeAlias = Annotated[ProductCodeType | str, open_enum_validator(ProductCodeType)]
