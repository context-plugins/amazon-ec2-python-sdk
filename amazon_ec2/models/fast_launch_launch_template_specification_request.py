from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FastLaunchLaunchTemplateSpecificationRequest(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """Specify the ID of the launch template that the AMI should use for Windows fast launch."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """Specify the name of the launch template that the AMI should use for Windows fast launch."""

    version: str = Field(alias="Version")
    """Specify the version of the launch template that the AMI should use for Windows fast launch."""


class FastLaunchLaunchTemplateSpecificationRequestDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version: str
