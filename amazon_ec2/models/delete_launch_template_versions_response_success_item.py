from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteLaunchTemplateVersionsResponseSuccessItem(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template."""

    version_number: Optional[int] = Field(default=UNSET, alias="VersionNumber")
    """The version number of the launch template."""


class DeleteLaunchTemplateVersionsResponseSuccessItemDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version_number: NotRequired[int]
