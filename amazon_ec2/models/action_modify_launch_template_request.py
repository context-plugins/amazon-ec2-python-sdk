from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyLaunchTemplateRequest(SdkBaseModel):
    action: Literal["ModifyLaunchTemplate"] = Field(default="ModifyLaunchTemplate", alias="Action")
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

    default_version: Optional[str] = Field(default=UNSET, alias="DefaultVersion")
    """The version number of the launch template to set as the default version."""


class ActionModifyLaunchTemplateRequestDict(TypedDict):
    action: Literal["ModifyLaunchTemplate"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    default_version: NotRequired[str]
