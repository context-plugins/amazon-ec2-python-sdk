from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.replacement_strategy_amazon_elastic_compute_cloud_operations_api import (
    ReplacementStrategyAmazonElasticComputeCloudOperationsApiOrStr,
)


class SpotCapacityRebalance(SdkBaseModel):
    replacement_strategy: Optional[ReplacementStrategyAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="ReplacementStrategy"
    )
    """The replacement strategy to use. Only available for fleets of type maintain. launch - Spot Fleet launches a new
    replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet. Spot
    Fleet does not terminate the instances that receive a rebalance notification. You can terminate the old instances,
    or you can leave them running. You are charged for all instances while they are running. launch-before-terminate -
    Spot Fleet launches a new replacement Spot Instance when a rebalance notification is emitted for an existing Spot
    Instance in the fleet, and t"""

    termination_delay: Optional[int] = Field(default=UNSET, alias="TerminationDelay")
    """The amount of time (in seconds) that Amazon EC2 waits before terminating the old Spot Instance after launching a
    new replacement Spot Instance. Required when ReplacementStrategy is set to launch-before-terminate. Not valid when
    ReplacementStrategy is set to launch. Valid values: Minimum value of 120 seconds. Maximum value of 7200 seconds."""


class SpotCapacityRebalanceDict(TypedDict):
    replacement_strategy: NotRequired[ReplacementStrategyAmazonElasticComputeCloudOperationsApiOrStr]
    termination_delay: NotRequired[int]
