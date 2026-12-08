from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_launch_template_specification import FleetLaunchTemplateSpecification, FleetLaunchTemplateSpecificationDict
from .launch_template_overrides import LaunchTemplateOverrides, LaunchTemplateOverridesDict


class LaunchTemplateConfig(SdkBaseModel):
    launch_template_specification: Optional[FleetLaunchTemplateSpecification] = Field(
        default=UNSET, alias="LaunchTemplateSpecification"
    )
    overrides: Optional[list[LaunchTemplateOverrides]] = Field(default=UNSET, alias="Overrides")
    """Any parameters that you specify override the same parameters in the launch template."""


class LaunchTemplateConfigDict(TypedDict):
    launch_template_specification: NotRequired[FleetLaunchTemplateSpecificationDict]
    overrides: NotRequired[list[LaunchTemplateOverridesDict]]
