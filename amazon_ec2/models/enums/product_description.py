from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProductDescription(str, Enum):
    """The Reserved Instance product platform description. Instances that include (Amazon VPC) in the description are
    for use with Amazon VPC."""

    LINUX_UNIX = "Linux/UNIX"
    LINUX_UNIX_AMAZON_VPC = "Linux/UNIX (Amazon VPC)"
    WINDOWS = "Windows"
    WINDOWS_AMAZON_VPC = "Windows (Amazon VPC)"

    __str__ = str.__str__


ProductDescriptionOrStr: TypeAlias = Annotated[ProductDescription | str, open_enum_validator(ProductDescription)]
