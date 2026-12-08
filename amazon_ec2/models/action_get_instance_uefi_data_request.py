from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetInstanceUefiDataRequest(SdkBaseModel):
    action: Literal["GetInstanceUefiData"] = Field(default="GetInstanceUefiData", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance from which to retrieve the UEFI data."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetInstanceUefiDataRequestDict(TypedDict):
    action: Literal["GetInstanceUefiData"]
    version: Literal["2016-11-15"]
    instance_id: str
    dry_run: NotRequired[bool]
