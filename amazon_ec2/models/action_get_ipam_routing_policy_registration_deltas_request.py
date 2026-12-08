from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.chronological_order import ChronologicalOrderOrStr


class ActionGetIpamRoutingPolicyRegistrationDeltasRequest(SdkBaseModel):
    action: Literal["GetIpamRoutingPolicyRegistrationDeltas"] = Field(
        default="GetIpamRoutingPolicyRegistrationDeltas", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_internet_registry_association_id: str = Field(alias="IpamInternetRegistryAssociationId")
    """The ID of the IPAM internet registry association."""

    delta_id: Optional[str] = Field(default=UNSET, alias="DeltaId")
    """Filter results to a specific delta ID."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start of the time range to filter deltas by."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end of the time range to filter deltas by."""

    chronological_order: Optional[ChronologicalOrderOrStr] = Field(default=UNSET, alias="ChronologicalOrder")
    """The chronological order to return results in. Valid values: forward | reverse."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. If not specified, all available results are returned.
    To retrieve the remaining results, make another call with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetIpamRoutingPolicyRegistrationDeltasRequestDict(TypedDict):
    action: Literal["GetIpamRoutingPolicyRegistrationDeltas"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_internet_registry_association_id: str
    delta_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    chronological_order: NotRequired[ChronologicalOrderOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
