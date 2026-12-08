from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fast_launch_launch_template_specification_request import (
    FastLaunchLaunchTemplateSpecificationRequest,
    FastLaunchLaunchTemplateSpecificationRequestDict,
)
from .fast_launch_snapshot_configuration_request import (
    FastLaunchSnapshotConfigurationRequest,
    FastLaunchSnapshotConfigurationRequestDict,
)


class ActionEnableFastLaunchRequest(SdkBaseModel):
    action: Literal["EnableFastLaunch"] = Field(default="EnableFastLaunch", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_id: str = Field(alias="ImageId")
    """Specify the ID of the image for which to enable Windows fast launch."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource to use for pre-provisioning the AMI for Windows fast launch. Supported values include:
    snapshot, which is the default value."""

    snapshot_configuration: Optional[FastLaunchSnapshotConfigurationRequest] = Field(
        default=UNSET, alias="SnapshotConfiguration"
    )
    launch_template: Optional[FastLaunchLaunchTemplateSpecificationRequest] = Field(
        default=UNSET, alias="LaunchTemplate"
    )
    max_parallel_launches: Optional[int] = Field(default=UNSET, alias="MaxParallelLaunches")
    """The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots
    for Windows fast launch. Value must be 6 or greater."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableFastLaunchRequestDict(TypedDict):
    action: Literal["EnableFastLaunch"]
    version: Literal["2016-11-15"]
    image_id: str
    resource_type: NotRequired[str]
    snapshot_configuration: NotRequired[FastLaunchSnapshotConfigurationRequestDict]
    launch_template: NotRequired[FastLaunchLaunchTemplateSpecificationRequestDict]
    max_parallel_launches: NotRequired[int]
    dry_run: NotRequired[bool]
