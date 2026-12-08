from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteLaunchTemplateVersionsRequest(SdkBaseModel):
    action: Literal["DeleteLaunchTemplateVersions"] = Field(default="DeleteLaunchTemplateVersions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template. You must specify either the launch template ID or the launch template name, but
    not both."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template. You must specify either the launch template ID or the launch template name, but
    not both."""

    versions: list[str] = Field(alias="Versions")
    """The version numbers of one or more launch template versions to delete. You can specify up to 200 launch template
    version numbers."""


class ActionDeleteLaunchTemplateVersionsRequestDict(TypedDict):
    action: Literal["DeleteLaunchTemplateVersions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    versions: list[str]
