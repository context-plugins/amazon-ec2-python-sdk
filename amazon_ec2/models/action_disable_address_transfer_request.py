from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisableAddressTransferRequest(SdkBaseModel):
    action: Literal["DisableAddressTransfer"] = Field(default="DisableAddressTransfer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    allocation_id: str = Field(alias="AllocationId")
    """The allocation ID of an Elastic IP address."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisableAddressTransferRequestDict(TypedDict):
    action: Literal["DisableAddressTransfer"]
    version: Literal["2016-11-15"]
    allocation_id: str
    dry_run: NotRequired[bool]
