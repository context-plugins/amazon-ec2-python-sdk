from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReleaseAddressRequest(SdkBaseModel):
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The allocation ID. This parameter is required."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """Deprecated."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP
    addresses. If you provide an incorrect network border group, you receive an InvalidAddress.NotFound error."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ReleaseAddressRequestDict(TypedDict):
    allocation_id: NotRequired[str]
    public_ip: NotRequired[str]
    network_border_group: NotRequired[str]
    dry_run: NotRequired[bool]
