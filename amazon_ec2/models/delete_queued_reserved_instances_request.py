from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteQueuedReservedInstancesRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    reserved_instances_ids: list[str] = Field(alias="ReservedInstancesIds")
    """The IDs of the Reserved Instances."""


class DeleteQueuedReservedInstancesRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    reserved_instances_ids: list[str]
