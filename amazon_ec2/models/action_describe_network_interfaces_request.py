from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNetworkInterfacesRequest(SdkBaseModel):
    action: Literal["DescribeNetworkInterfaces"] = Field(default="DescribeNetworkInterfaces", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. You cannot specify this parameter and the network interface IDs parameter in the
    same request. For more information, see Pagination."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_interface_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInterfaceIds")
    """The network interface IDs. Default: Describes all your network interfaces."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. association.allocation-id - The allocation ID returned when you allocated the Elastic IP
    address (IPv4) for your network interface. association.association-id - The association ID returned when the network
    interface was associated with an IPv4 address. addresses.association.owner-id - The owner ID of the addresses
    associated with the network interface. addresses.association.public-ip - The association ID returned when the
    network interface was associated with the Elastic IP address (IPv4). addresses.primary - Whether the private IPv4
    address is the primary IP address assoc"""


class ActionDescribeNetworkInterfacesRequestDict(TypedDict):
    action: Literal["DescribeNetworkInterfaces"]
    version: Literal["2016-11-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    include_managed_resources: NotRequired[bool]
    dry_run: NotRequired[bool]
    network_interface_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
