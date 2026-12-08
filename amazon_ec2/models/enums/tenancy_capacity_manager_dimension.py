from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyCapacityManagerDimension(str, Enum):
    """The tenancy of the EC2 instances associated with this capacity dimension. Valid values are 'default' for shared
    tenancy, 'dedicated' for dedicated instances, or 'host' for dedicated hosts."""

    DEFAULT = "default"
    DEDICATED = "dedicated"

    __str__ = str.__str__


TenancyCapacityManagerDimensionOrStr: TypeAlias = Annotated[
    TenancyCapacityManagerDimension | str, open_enum_validator(TenancyCapacityManagerDimension)
]
