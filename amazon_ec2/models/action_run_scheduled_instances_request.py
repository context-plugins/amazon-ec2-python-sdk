from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_instances_launch_specification import (
    ScheduledInstancesLaunchSpecification,
    ScheduledInstancesLaunchSpecificationDict,
)


class ActionRunScheduledInstancesRequest(SdkBaseModel):
    action: Literal["RunScheduledInstances"] = Field(default="RunScheduledInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that ensures the idempotency of the request. For more information, see Ensuring
    Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances. Default: 1"""

    launch_specification: ScheduledInstancesLaunchSpecification = Field(alias="LaunchSpecification")
    scheduled_instance_id: str = Field(alias="ScheduledInstanceId")
    """The Scheduled Instance ID."""


class ActionRunScheduledInstancesRequestDict(TypedDict):
    action: Literal["RunScheduledInstances"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    instance_count: NotRequired[int]
    launch_specification: ScheduledInstancesLaunchSpecificationDict
    scheduled_instance_id: str
