from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.excess_capacity_termination_policy import ExcessCapacityTerminationPolicyOrStr
from .fleet_launch_template_config_request import FleetLaunchTemplateConfigRequest, FleetLaunchTemplateConfigRequestDict
from .target_capacity_specification_request import (
    TargetCapacitySpecificationRequest,
    TargetCapacitySpecificationRequestDict,
)


class ActionModifyFleetRequest(SdkBaseModel):
    action: Literal["ModifyFleet"] = Field(default="ModifyFleet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    excess_capacity_termination_policy: Optional[ExcessCapacityTerminationPolicyOrStr] = Field(
        default=UNSET, alias="ExcessCapacityTerminationPolicy"
    )
    """Indicates whether running instances should be terminated if the total target capacity of the EC2 Fleet is
    decreased below the current size of the EC2 Fleet. Supported only for fleets of type maintain."""

    launch_template_configs: Optional[list[FleetLaunchTemplateConfigRequest]] = Field(
        default=UNSET, alias="LaunchTemplateConfigs"
    )
    """The launch template and overrides."""

    fleet_id: str = Field(alias="FleetId")
    """The ID of the EC2 Fleet."""

    target_capacity_specification: Optional[TargetCapacitySpecificationRequest] = Field(
        default=UNSET, alias="TargetCapacitySpecification"
    )
    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""


class ActionModifyFleetRequestDict(TypedDict):
    action: Literal["ModifyFleet"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    excess_capacity_termination_policy: NotRequired[ExcessCapacityTerminationPolicyOrStr]
    launch_template_configs: NotRequired[list[FleetLaunchTemplateConfigRequestDict]]
    fleet_id: str
    target_capacity_specification: NotRequired[TargetCapacitySpecificationRequestDict]
    context: NotRequired[str]
