from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetSubnetCidrReservationsRequest(SdkBaseModel):
    action: Literal["GetSubnetCidrReservations"] = Field(default="GetSubnetCidrReservations", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. reservationType - The type of reservation (prefix | explicit). subnet-id - The ID of the
    subnet. tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and
    the tag value as the filter value. For example, to find all resources that have a tag with the key Owner and the
    value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The key of a tag
    assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of
    the tag value."""

    subnet_id: str = Field(alias="SubnetId")
    """The ID of the subnet."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""


class ActionGetSubnetCidrReservationsRequestDict(TypedDict):
    action: Literal["GetSubnetCidrReservations"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    subnet_id: str
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
