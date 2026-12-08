from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeDhcpOptionsRequest(SdkBaseModel):
    action: Literal["DescribeDhcpOptions"] = Field(default="DescribeDhcpOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dhcp_options_ids: Optional[list[str]] = Field(default=UNSET, alias="DhcpOptionsIds")
    """The IDs of DHCP option sets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. dhcp-options-id - The ID of a DHCP options set. key - The key for one of the options (for example,
    domain-name). value - The value for one of the options. owner-id - The ID of the Amazon Web Services account that
    owns the DHCP options set. tag - The key/value combination of a tag assigned to the resource. Use the tag key in the
    filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key
    Owner and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The key
    of a tag assigned to the re"""


class ActionDescribeDhcpOptionsRequestDict(TypedDict):
    action: Literal["DescribeDhcpOptions"]
    version: Literal["2016-11-15"]
    dhcp_options_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
