from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptions(str, Enum):
    """The behavior when a Spot Instance is interrupted."""

    HIBERNATE = "hibernate"
    STOP = "stop"
    TERMINATE = "terminate"

    __str__ = str.__str__


InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptionsOrStr: TypeAlias = Annotated[
    InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptions | str,
    open_enum_validator(InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptions),
]
