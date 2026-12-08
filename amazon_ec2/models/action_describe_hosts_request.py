from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeHostsRequest(SdkBaseModel):
    action: Literal["DescribeHosts"] = Field(default="DescribeHosts", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    host_ids: Optional[list[str]] = Field(default=UNSET, alias="HostIds")
    """The IDs of the Dedicated Hosts. The IDs are used for targeted instance launches."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the returned nextToken value. This value can be between 5 and 500. If maxResults is
    given a larger value than 500, you receive an error. You cannot specify this parameter and the host IDs parameter in
    the same request."""

    filter: Optional[list[Filter]] = Field(default=UNSET, alias="Filter")
    """The filters. auto-placement - Whether auto-placement is enabled or disabled (on | off). availability-zone - The
    Availability Zone of the host. client-token - The idempotency token that you provided when you allocated the host.
    host-reservation-id - The ID of the reservation assigned to this host. instance-type - The instance type size that
    the Dedicated Host is configured to support. state - The allocation state of the Dedicated Host (available |
    under-assessment | permanent-failure | released | released-permanent-failure). tag-key - The key of a tag assigned
    to the resource. Use this filter t"""


class ActionDescribeHostsRequestDict(TypedDict):
    action: Literal["DescribeHosts"]
    version: Literal["2016-11-15"]
    host_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filter: NotRequired[list[FilterDict]]
