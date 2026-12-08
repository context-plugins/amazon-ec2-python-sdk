from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeMacHostsRequest(SdkBaseModel):
    action: Literal["DescribeMacHosts"] = Field(default="DescribeMacHosts", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The Availability Zone of the EC2 Mac Dedicated Host. instance-type - The
    instance type size that the EC2 Mac Dedicated Host is configured to support."""

    host_ids: Optional[list[str]] = Field(default=UNSET, alias="HostIds")
    """The IDs of the EC2 Mac Dedicated Hosts."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the returned nextToken value. This value can be between 5 and 500. If maxResults is
    given a larger value than 500, you receive an error."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class ActionDescribeMacHostsRequestDict(TypedDict):
    action: Literal["DescribeMacHosts"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    host_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
