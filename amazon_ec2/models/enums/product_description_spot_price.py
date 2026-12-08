from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProductDescriptionSpotPrice(str, Enum):
    """A general description of the AMI."""

    LINUX_UNIX = "Linux/UNIX"
    LINUX_UNIX_AMAZON_VPC = "Linux/UNIX (Amazon VPC)"
    WINDOWS = "Windows"
    WINDOWS_AMAZON_VPC = "Windows (Amazon VPC)"

    __str__ = str.__str__


ProductDescriptionSpotPriceOrStr: TypeAlias = Annotated[
    ProductDescriptionSpotPrice | str, open_enum_validator(ProductDescriptionSpotPrice)
]
