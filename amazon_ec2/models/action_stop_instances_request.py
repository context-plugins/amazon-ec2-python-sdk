from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionStopInstancesRequest(SdkBaseModel):
    action: Literal["StopInstances"] = Field(default="StopInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The IDs of the instances."""

    hibernate: Optional[bool] = Field(default=UNSET, alias="Hibernate")
    """Hibernates the instance if the instance was enabled for hibernation at launch. If the instance cannot hibernate
    successfully, a normal shutdown occurs. For more information, see Hibernate your Amazon EC2 instance in the Amazon
    EC2 User Guide. Default: false"""

    skip_os_shutdown: Optional[bool] = Field(default=UNSET, alias="SkipOsShutdown")
    """Specifies whether to bypass the graceful OS shutdown process when the instance is stopped. Bypassing the graceful
    OS shutdown might result in data loss or corruption (for example, memory contents not flushed to disk or loss of
    in-flight IOs) or skipped shutdown scripts. Default: false"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces the instance to stop. The instance will first attempt a graceful shutdown, which includes flushing file
    system caches and metadata. If the graceful shutdown fails to complete within the timeout period, the instance shuts
    down forcibly without flushing the file system caches and metadata. After using this option, you must perform file
    system check and repair procedures. This option is not recommended for Windows instances. For more information, see
    Troubleshoot Amazon EC2 instance stop issues in the Amazon EC2 User Guide. Default: false"""


class ActionStopInstancesRequestDict(TypedDict):
    action: Literal["StopInstances"]
    version: Literal["2016-11-15"]
    instance_ids: list[str]
    hibernate: NotRequired[bool]
    skip_os_shutdown: NotRequired[bool]
    dry_run: NotRequired[bool]
    force: NotRequired[bool]
