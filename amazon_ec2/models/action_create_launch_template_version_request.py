from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .request_launch_template_data import RequestLaunchTemplateData, RequestLaunchTemplateDataDict


class ActionCreateLaunchTemplateVersionRequest(SdkBaseModel):
    action: Literal["CreateLaunchTemplateVersion"] = Field(default="CreateLaunchTemplateVersion", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If a client token isn't
    specified, a randomly generated token is used in the request to ensure idempotency. For more information, see
    Ensuring idempotency. Constraint: Maximum 128 ASCII characters."""

    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template. You must specify either the launch template ID or the launch template name, but
    not both."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template. You must specify either the launch template ID or the launch template name, but
    not both."""

    source_version: Optional[str] = Field(default=UNSET, alias="SourceVersion")
    """The version of the launch template on which to base the new version. Snapshots applied to the block device
    mapping are ignored when creating a new version unless they are explicitly included. If you specify this parameter,
    the new version inherits the launch parameters from the source version. If you specify additional launch parameters
    for the new version, they overwrite any corresponding launch parameters inherited from the source version. If you
    omit this parameter, the new version contains only the launch parameters that you specify for the new version."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """A description for the version of the launch template."""

    launch_template_data: RequestLaunchTemplateData = Field(alias="LaunchTemplateData")
    resolve_alias: Optional[bool] = Field(default=UNSET, alias="ResolveAlias")
    """If true, and if a Systems Manager parameter is specified for ImageId, the AMI ID is displayed in the response for
    imageID. For more information, see Use a Systems Manager parameter instead of an AMI ID in the Amazon EC2 User
    Guide. Default: false"""


class ActionCreateLaunchTemplateVersionRequestDict(TypedDict):
    action: Literal["CreateLaunchTemplateVersion"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    source_version: NotRequired[str]
    version_description: NotRequired[str]
    launch_template_data: RequestLaunchTemplateDataDict
    resolve_alias: NotRequired[bool]
