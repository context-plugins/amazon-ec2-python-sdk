from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyCapacityBlockOffering(str, Enum):
    """The tenancy of the Capacity Block."""

    DEFAULT = "default"
    DEDICATED = "dedicated"

    __str__ = str.__str__


TenancyCapacityBlockOfferingOrStr: TypeAlias = Annotated[
    TenancyCapacityBlockOffering | str, open_enum_validator(TenancyCapacityBlockOffering)
]
