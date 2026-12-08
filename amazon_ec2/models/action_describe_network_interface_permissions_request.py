from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNetworkInterfacePermissionsRequest(SdkBaseModel):
    action: Literal["DescribeNetworkInterfacePermissions"] = Field(
        default="DescribeNetworkInterfacePermissions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_interface_permission_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInterfacePermissionIds")
    """The network interface permission IDs."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. network-interface-permission.network-interface-permission-id - The ID of the permission.
    network-interface-permission.network-interface-id - The ID of the network interface.
    network-interface-permission.aws-account-id - The Amazon Web Services account ID.
    network-interface-permission.aws-service - The Amazon Web Services service. network-interface-permission.permission
    - The type of permission (INSTANCE-ATTACH | EIP-ASSOCIATE)."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. If this parameter is not specified, up to 50 results are returned by default. For
    more information, see Pagination."""


class ActionDescribeNetworkInterfacePermissionsRequestDict(TypedDict):
    action: Literal["DescribeNetworkInterfacePermissions"]
    version: Literal["2016-11-15"]
    network_interface_permission_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
