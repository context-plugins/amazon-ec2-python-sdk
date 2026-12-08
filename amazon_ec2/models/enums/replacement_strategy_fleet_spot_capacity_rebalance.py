from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplacementStrategyFleetSpotCapacityRebalance(str, Enum):
    """The replacement strategy to use. Only available for fleets of type maintain. launch - EC2 Fleet launches a new
    replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet. EC2
    Fleet does not terminate the instances that receive a rebalance notification. You can terminate the old instances,
    or you can leave them running. You are charged for all instances while they are running. launch-before-terminate -
    EC2 Fleet launches a new replacement Spot Instance when a rebalance notification is emitted for an existing Spot
    Instance in the fleet, and then"""

    LAUNCH = "launch"
    LAUNCH_BEFORE_TERMINATE = "launch-before-terminate"

    __str__ = str.__str__


ReplacementStrategyFleetSpotCapacityRebalanceOrStr: TypeAlias = Annotated[
    ReplacementStrategyFleetSpotCapacityRebalance | str,
    open_enum_validator(ReplacementStrategyFleetSpotCapacityRebalance),
]
