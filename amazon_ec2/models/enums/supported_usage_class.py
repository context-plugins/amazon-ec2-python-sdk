from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedUsageClass(str, Enum):
    SPOT = "spot"
    ON_DEMAND = "on-demand"
    CAPACITY_BLOCK = "capacity-block"

    __str__ = str.__str__


SupportedUsageClassOrStr: TypeAlias = Annotated[SupportedUsageClass | str, open_enum_validator(SupportedUsageClass)]
