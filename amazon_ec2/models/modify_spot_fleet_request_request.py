from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.excess_capacity_termination_policy_variant_dnxhev import ExcessCapacityTerminationPolicyVariantDnxhevOrStr
from .launch_template_config import LaunchTemplateConfig, LaunchTemplateConfigDict


class ModifySpotFleetRequestRequest(SdkBaseModel):
    launch_template_configs: Optional[list[LaunchTemplateConfig]] = Field(default=UNSET, alias="LaunchTemplateConfigs")
    """The launch template and overrides. You can only use this parameter if you specified a launch template
    (LaunchTemplateConfigs) in your Spot Fleet request. If you specified LaunchSpecifications in your Spot Fleet
    request, then omit this parameter."""

    on_demand_target_capacity: Optional[int] = Field(default=UNSET, alias="OnDemandTargetCapacity")
    """The number of On-Demand Instances in the fleet."""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""

    spot_fleet_request_id: str = Field(alias="SpotFleetRequestId")
    """The ID of the Spot Fleet request."""

    target_capacity: Optional[int] = Field(default=UNSET, alias="TargetCapacity")
    """The size of the fleet."""

    excess_capacity_termination_policy: Optional[ExcessCapacityTerminationPolicyVariantDnxhevOrStr] = Field(
        default=UNSET, alias="ExcessCapacityTerminationPolicy"
    )
    """Indicates whether running instances should be terminated if the target capacity of the Spot Fleet request is
    decreased below the current size of the Spot Fleet. Supported only for fleets of type maintain."""


class ModifySpotFleetRequestRequestDict(TypedDict):
    launch_template_configs: NotRequired[list[LaunchTemplateConfigDict]]
    on_demand_target_capacity: NotRequired[int]
    context: NotRequired[str]
    spot_fleet_request_id: str
    target_capacity: NotRequired[int]
    excess_capacity_termination_policy: NotRequired[ExcessCapacityTerminationPolicyVariantDnxhevOrStr]
