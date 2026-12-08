from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelSpotFleetRequestsRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    spot_fleet_request_ids: list[str] = Field(alias="SpotFleetRequestIds")
    """The IDs of the Spot Fleet requests. Constraint: You can specify up to 100 IDs in a single request."""

    terminate_instances: bool = Field(alias="TerminateInstances")
    """Indicates whether to terminate the associated instances when the Spot Fleet request is canceled. The default is
    to terminate the instances. To let the instances continue to run after the Spot Fleet request is canceled, specify
    no-terminate-instances."""


class CancelSpotFleetRequestsRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    spot_fleet_request_ids: list[str]
    terminate_instances: bool
