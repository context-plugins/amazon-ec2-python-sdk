from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionStartInstancesRequest(SdkBaseModel):
    action: Literal["StartInstances"] = Field(default="StartInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The IDs of the instances."""

    additional_info: Optional[str] = Field(default=UNSET, alias="AdditionalInfo")
    """Reserved."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionStartInstancesRequestDict(TypedDict):
    action: Literal["StartInstances"]
    version: Literal["2016-11-15"]
    instance_ids: list[str]
    additional_info: NotRequired[str]
    dry_run: NotRequired[bool]
