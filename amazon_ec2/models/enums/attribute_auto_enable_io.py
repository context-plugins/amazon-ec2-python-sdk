from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeAutoEnableIo(str, Enum):
    """The attribute of the volume. This parameter is required."""

    AUTO_ENABLE_IO = "autoEnableIO"
    PRODUCT_CODES = "productCodes"

    __str__ = str.__str__


AttributeAutoEnableIoOrStr: TypeAlias = Annotated[
    AttributeAutoEnableIo | str, open_enum_validator(AttributeAutoEnableIo)
]
