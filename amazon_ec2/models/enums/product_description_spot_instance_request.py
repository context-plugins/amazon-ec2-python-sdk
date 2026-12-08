from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProductDescriptionSpotInstanceRequest(str, Enum):
    """The product description associated with the Spot Instance."""

    LINUX_UNIX = "Linux/UNIX"
    LINUX_UNIX_AMAZON_VPC = "Linux/UNIX (Amazon VPC)"
    WINDOWS = "Windows"
    WINDOWS_AMAZON_VPC = "Windows (Amazon VPC)"

    __str__ = str.__str__


ProductDescriptionSpotInstanceRequestOrStr: TypeAlias = Annotated[
    ProductDescriptionSpotInstanceRequest | str, open_enum_validator(ProductDescriptionSpotInstanceRequest)
]
