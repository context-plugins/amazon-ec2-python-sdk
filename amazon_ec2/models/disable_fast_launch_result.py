from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_disable_fast_launch_result import ResourceTypeDisableFastLaunchResultOrStr
from .enums.state_enabling import StateEnablingOrStr
from .fast_launch_launch_template_specification_response import (
    FastLaunchLaunchTemplateSpecificationResponse,
    FastLaunchLaunchTemplateSpecificationResponseDict,
)
from .fast_launch_snapshot_configuration_response import (
    FastLaunchSnapshotConfigurationResponse,
    FastLaunchSnapshotConfigurationResponseDict,
)


class DisableFastLaunchResult(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the image for which Windows fast launch was disabled."""

    resource_type: Optional[ResourceTypeDisableFastLaunchResultOrStr] = Field(default=UNSET, alias="ResourceType")
    """The pre-provisioning resource type that must be cleaned after turning off Windows fast launch for the Windows
    AMI. Supported values include: snapshot."""

    snapshot_configuration: Optional[FastLaunchSnapshotConfigurationResponse] = Field(
        default=UNSET, alias="SnapshotConfiguration"
    )
    launch_template: Optional[FastLaunchLaunchTemplateSpecificationResponse] = Field(
        default=UNSET, alias="LaunchTemplate"
    )
    max_parallel_launches: Optional[int] = Field(default=UNSET, alias="MaxParallelLaunches")
    """The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots
    for Windows fast launch."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The owner of the Windows AMI for which Windows fast launch was disabled."""

    state: Optional[StateEnablingOrStr] = Field(default=UNSET, alias="State")
    """The current state of Windows fast launch for the specified Windows AMI."""

    state_transition_reason: Optional[str] = Field(default=UNSET, alias="StateTransitionReason")
    """The reason that the state changed for Windows fast launch for the Windows AMI."""

    state_transition_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateTransitionTime")
    """The time that the state changed for Windows fast launch for the Windows AMI."""


class DisableFastLaunchResultDict(TypedDict):
    image_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeDisableFastLaunchResultOrStr]
    snapshot_configuration: NotRequired[FastLaunchSnapshotConfigurationResponseDict]
    launch_template: NotRequired[FastLaunchLaunchTemplateSpecificationResponseDict]
    max_parallel_launches: NotRequired[int]
    owner_id: NotRequired[str]
    state: NotRequired[StateEnablingOrStr]
    state_transition_reason: NotRequired[str]
    state_transition_time: NotRequired[RFC3339DateTime]
