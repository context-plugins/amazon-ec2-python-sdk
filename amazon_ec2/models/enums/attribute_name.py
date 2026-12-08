from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeName(str, Enum):
    SUPPORTED_PLATFORMS = "supported-platforms"
    DEFAULT_VPC = "default-vpc"

    __str__ = str.__str__


AttributeNameOrStr: TypeAlias = Annotated[AttributeName | str, open_enum_validator(AttributeName)]
