from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteQueuedReservedInstancesRequest(SdkBaseModel):
    action: Literal["DeleteQueuedReservedInstances"] = Field(default="DeleteQueuedReservedInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    reserved_instances_ids: list[str] = Field(alias="ReservedInstancesIds")
    """The IDs of the Reserved Instances."""


class ActionDeleteQueuedReservedInstancesRequestDict(TypedDict):
    action: Literal["DeleteQueuedReservedInstances"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    reserved_instances_ids: list[str]
