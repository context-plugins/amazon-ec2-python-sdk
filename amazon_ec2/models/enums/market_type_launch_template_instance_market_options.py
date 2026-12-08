from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketTypeLaunchTemplateInstanceMarketOptions(str, Enum):
    """The market type."""

    SPOT = "spot"
    CAPACITY_BLOCK = "capacity-block"
    INTERRUPTIBLE_CAPACITY_RESERVATION = "interruptible-capacity-reservation"
    ON_DEMAND = "on-demand"

    __str__ = str.__str__


MarketTypeLaunchTemplateInstanceMarketOptionsOrStr: TypeAlias = Annotated[
    MarketTypeLaunchTemplateInstanceMarketOptions | str,
    open_enum_validator(MarketTypeLaunchTemplateInstanceMarketOptions),
]
