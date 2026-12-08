from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProductDescriptionVariantTtlxai(str, Enum):
    """The Reserved Instance product platform description."""

    LINUX_UNIX = "Linux/UNIX"
    LINUX_UNIX_AMAZON_VPC = "Linux/UNIX (Amazon VPC)"
    WINDOWS = "Windows"
    WINDOWS_AMAZON_VPC = "Windows (Amazon VPC)"

    __str__ = str.__str__


ProductDescriptionVariantTtlxaiOrStr: TypeAlias = Annotated[
    ProductDescriptionVariantTtlxai | str, open_enum_validator(ProductDescriptionVariantTtlxai)
]
