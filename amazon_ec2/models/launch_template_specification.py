from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateSpecification(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template. You must specify either the launch template ID or the launch template name, but
    not both."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template. You must specify either the launch template ID or the launch template name, but
    not both."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The launch template version number, $Latest, or $Default. A value of $Latest uses the latest version of the
    launch template. A value of $Default uses the default version of the launch template. Default: The default version
    of the launch template."""


class LaunchTemplateSpecificationDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version: NotRequired[str]
