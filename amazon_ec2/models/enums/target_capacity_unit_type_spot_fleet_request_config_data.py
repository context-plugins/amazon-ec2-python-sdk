from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetCapacityUnitTypeSpotFleetRequestConfigData(str, Enum):
    """The unit for the target capacity. You can specify this parameter only when using attribute-based instance type
    selection. Default: units (the number of instances)"""

    VCPU = "vcpu"
    MEMORY_MIB = "memory-mib"
    UNITS = "units"

    __str__ = str.__str__


TargetCapacityUnitTypeSpotFleetRequestConfigDataOrStr: TypeAlias = Annotated[
    TargetCapacityUnitTypeSpotFleetRequestConfigData | str,
    open_enum_validator(TargetCapacityUnitTypeSpotFleetRequestConfigData),
]
