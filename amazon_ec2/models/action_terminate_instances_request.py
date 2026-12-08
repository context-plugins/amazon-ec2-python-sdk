from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTerminateInstancesRequest(SdkBaseModel):
    action: Literal["TerminateInstances"] = Field(default="TerminateInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The IDs of the instances. Constraints: Up to 1000 instance IDs. We recommend breaking up this request into
    smaller batches."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces the instances to terminate. The instance will first attempt a graceful shutdown, which includes flushing
    file system caches and metadata. If the graceful shutdown fails to complete within the timeout period, the instance
    shuts down forcibly without flushing the file system caches and metadata."""

    skip_os_shutdown: Optional[bool] = Field(default=UNSET, alias="SkipOsShutdown")
    """Specifies whether to bypass the graceful OS shutdown process when the instance is terminated. Default: false"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionTerminateInstancesRequestDict(TypedDict):
    action: Literal["TerminateInstances"]
    version: Literal["2016-11-15"]
    instance_ids: list[str]
    force: NotRequired[bool]
    skip_os_shutdown: NotRequired[bool]
    dry_run: NotRequired[bool]
