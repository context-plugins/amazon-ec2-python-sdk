from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeWithoutCapacityreservation(str, Enum):
    """The source resource type."""

    VPC = "vpc"

    __str__ = str.__str__


ResourceTypeWithoutCapacityreservationOrStr: TypeAlias = Annotated[
    ResourceTypeWithoutCapacityreservation | str, open_enum_validator(ResourceTypeWithoutCapacityreservation)
]
