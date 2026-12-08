from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRebootInstancesRequest(SdkBaseModel):
    action: Literal["RebootInstances"] = Field(default="RebootInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The instance IDs."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionRebootInstancesRequestDict(TypedDict):
    action: Literal["RebootInstances"]
    version: Literal["2016-11-15"]
    instance_ids: list[str]
    dry_run: NotRequired[bool]
