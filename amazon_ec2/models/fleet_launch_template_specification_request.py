from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FleetLaunchTemplateSpecificationRequest(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template. You must specify the LaunchTemplateId or the LaunchTemplateName, but not both."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template. You must specify the LaunchTemplateName or the LaunchTemplateId, but not
    both."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The launch template version number, $Latest, or $Default. You must specify a value, otherwise the request fails.
    If the value is $Latest, Amazon EC2 uses the latest version of the launch template. If the value is $Default, Amazon
    EC2 uses the default version of the launch template."""

    launch_template_specification_user_data: Optional[str] = Field(
        default=UNSET, alias="LaunchTemplateSpecificationUserData"
    )
    """The base64-encoded user data for instances launched by the fleet. User data is limited to 16 KB, in raw form,
    before it is base64-encoded. Supported only for fleets of type instant."""


class FleetLaunchTemplateSpecificationRequestDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version: NotRequired[str]
    launch_template_specification_user_data: NotRequired[str]
