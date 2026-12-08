from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteFleetsRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    fleet_ids: list[str] = Field(alias="FleetIds")
    """The IDs of the EC2 Fleets. Constraints: In a single request, you can specify up to 25 instant fleet IDs and up to
    100 maintain or request fleet IDs."""

    terminate_instances: bool = Field(alias="TerminateInstances")
    """Indicates whether to terminate the associated instances when the EC2 Fleet is deleted. The default is to
    terminate the instances. To let the instances continue to run after the EC2 Fleet is deleted, specify
    no-terminate-instances. Supported only for fleets of type maintain and request. For instant fleets, you cannot
    specify NoTerminateInstances. A deleted instant fleet with running instances is not supported."""


class DeleteFleetsRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    fleet_ids: list[str]
    terminate_instances: bool
