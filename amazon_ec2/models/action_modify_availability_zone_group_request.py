from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.opt_in_status_without_optinnotrequired import OptInStatusWithoutOptinnotrequiredOrStr


class ActionModifyAvailabilityZoneGroupRequest(SdkBaseModel):
    action: Literal["ModifyAvailabilityZoneGroup"] = Field(default="ModifyAvailabilityZoneGroup", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_name: str = Field(alias="GroupName")
    """The name of the Availability Zone group, Local Zone group, or Wavelength Zone group."""

    opt_in_status: OptInStatusWithoutOptinnotrequiredOrStr = Field(alias="OptInStatus")
    """Indicates whether to opt in to the zone group. The only valid value is opted-in. You must contact Amazon Web
    Services Support to opt out of a Local Zone or Wavelength Zone group."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyAvailabilityZoneGroupRequestDict(TypedDict):
    action: Literal["ModifyAvailabilityZoneGroup"]
    version: Literal["2016-11-15"]
    group_name: str
    opt_in_status: OptInStatusWithoutOptinnotrequiredOrStr
    dry_run: NotRequired[bool]
