from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_describe_fast_launch_images_success_item import (
    ResourceTypeDescribeFastLaunchImagesSuccessItemOrStr,
)
from .enums.state_enabling import StateEnablingOrStr
from .fast_launch_launch_template_specification_response import (
    FastLaunchLaunchTemplateSpecificationResponse,
    FastLaunchLaunchTemplateSpecificationResponseDict,
)
from .fast_launch_snapshot_configuration_response import (
    FastLaunchSnapshotConfigurationResponse,
    FastLaunchSnapshotConfigurationResponseDict,
)


class DescribeFastLaunchImagesSuccessItem(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The image ID that identifies the Windows fast launch enabled image."""

    resource_type: Optional[ResourceTypeDescribeFastLaunchImagesSuccessItemOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The resource type that Amazon EC2 uses for pre-provisioning the Windows AMI. Supported values include:
    snapshot."""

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
    """The owner ID for the Windows fast launch enabled AMI."""

    state: Optional[StateEnablingOrStr] = Field(default=UNSET, alias="State")
    """The current state of Windows fast launch for the specified Windows AMI."""

    state_transition_reason: Optional[str] = Field(default=UNSET, alias="StateTransitionReason")
    """The reason that Windows fast launch for the AMI changed to the current state."""

    state_transition_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateTransitionTime")
    """The time that Windows fast launch for the AMI changed to the current state."""


class DescribeFastLaunchImagesSuccessItemDict(TypedDict):
    image_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeDescribeFastLaunchImagesSuccessItemOrStr]
    snapshot_configuration: NotRequired[FastLaunchSnapshotConfigurationResponseDict]
    launch_template: NotRequired[FastLaunchLaunchTemplateSpecificationResponseDict]
    max_parallel_launches: NotRequired[int]
    owner_id: NotRequired[str]
    state: NotRequired[StateEnablingOrStr]
    state_transition_reason: NotRequired[str]
    state_transition_time: NotRequired[RFC3339DateTime]
