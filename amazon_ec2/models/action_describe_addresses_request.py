from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeAddressesRequest(SdkBaseModel):
    action: Literal["DescribeAddresses"] = Field(default="DescribeAddresses", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    public_ips: Optional[list[str]] = Field(default=UNSET, alias="PublicIps")
    """One or more Elastic IP addresses. Default: Describes all your Elastic IP addresses."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. allocation-id - The allocation ID for the
    address. association-id - The association ID for the address. instance-id - The ID of the instance the address is
    associated with, if any. network-border-group - A unique set of Availability Zones, Local Zones, or Wavelength Zones
    from where Amazon Web Services advertises IP addresses. network-interface-id - The ID of the network interface that
    the address is associated with, if any. network-interface-owner-id - The Amazon Web Services account ID of the
    owner. private-ip-address - The pri"""

    allocation_ids: Optional[list[str]] = Field(default=UNSET, alias="AllocationIds")
    """Information about the allocation IDs."""


class ActionDescribeAddressesRequestDict(TypedDict):
    action: Literal["DescribeAddresses"]
    version: Literal["2016-11-15"]
    public_ips: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    allocation_ids: NotRequired[list[str]]
