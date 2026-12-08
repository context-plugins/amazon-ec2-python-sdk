from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FastLaunchLaunchTemplateSpecificationResponse(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template that the AMI uses for Windows fast launch."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template that the AMI uses for Windows fast launch."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the launch template that the AMI uses for Windows fast launch."""


class FastLaunchLaunchTemplateSpecificationResponseDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version: NotRequired[str]
