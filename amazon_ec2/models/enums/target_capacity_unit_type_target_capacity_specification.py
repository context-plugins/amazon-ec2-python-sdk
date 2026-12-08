from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetCapacityUnitTypeTargetCapacitySpecification(str, Enum):
    """The unit for the target capacity."""

    VCPU = "vcpu"
    MEMORY_MIB = "memory-mib"
    UNITS = "units"

    __str__ = str.__str__


TargetCapacityUnitTypeTargetCapacitySpecificationOrStr: TypeAlias = Annotated[
    TargetCapacityUnitTypeTargetCapacitySpecification | str,
    open_enum_validator(TargetCapacityUnitTypeTargetCapacitySpecification),
]
