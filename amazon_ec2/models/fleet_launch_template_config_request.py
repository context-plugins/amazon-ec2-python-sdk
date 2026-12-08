from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_launch_template_overrides_request import (
    FleetLaunchTemplateOverridesRequest,
    FleetLaunchTemplateOverridesRequestDict,
)
from .fleet_launch_template_specification_request import (
    FleetLaunchTemplateSpecificationRequest,
    FleetLaunchTemplateSpecificationRequestDict,
)


class FleetLaunchTemplateConfigRequest(SdkBaseModel):
    launch_template_specification: Optional[FleetLaunchTemplateSpecificationRequest] = Field(
        default=UNSET, alias="LaunchTemplateSpecification"
    )
    overrides: Optional[list[FleetLaunchTemplateOverridesRequest]] = Field(default=UNSET, alias="Overrides")
    """Any parameters that you specify override the same parameters in the launch template. For fleets of type request
    and maintain, a maximum of 300 items is allowed across all launch templates."""


class FleetLaunchTemplateConfigRequestDict(TypedDict):
    launch_template_specification: NotRequired[FleetLaunchTemplateSpecificationRequestDict]
    overrides: NotRequired[list[FleetLaunchTemplateOverridesRequestDict]]
