from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSecondaryInterfacesRequest(SdkBaseModel):
    action: Literal["DescribeSecondaryInterfaces"] = Field(default="DescribeSecondaryInterfaces", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. attachment.attachment-id - The ID of the secondary interface attachment. attachment.instance-id -
    The ID of the instance to which the secondary interface is attached. attachment.instance-owner-id - The ID of the
    Amazon Web Services account that owns the instance to which the secondary interface is attached. attachment.status -
    The attachment status (attaching | attached | detaching | detached). private-ipv4-addresses.private-ip-address - The
    private IPv4 address associated with the secondary interface. owner-id - The ID of the Amazon Web Services account
    that owns the secondary in"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    secondary_interface_ids: Optional[list[str]] = Field(default=UNSET, alias="SecondaryInterfaceIds")
    """The IDs of the secondary interfaces."""


class ActionDescribeSecondaryInterfacesRequestDict(TypedDict):
    action: Literal["DescribeSecondaryInterfaces"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    secondary_interface_ids: NotRequired[list[str]]
