from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventInformation(SdkBaseModel):
    event_description: Optional[str] = Field(default=UNSET, alias="EventDescription")
    """The description of the event."""

    event_sub_type: Optional[str] = Field(default=UNSET, alias="EventSubType")
    """The event. error events: iamFleetRoleInvalid - The EC2 Fleet or Spot Fleet does not have the required permissions
    either to launch or terminate an instance. allLaunchSpecsTemporarilyBlacklisted - None of the configurations are
    valid, and several attempts to launch instances have failed. For more information, see the description of the event.
    spotInstanceCountLimitExceeded - You've reached the limit on the number of Spot Instances that you can launch.
    spotFleetRequestConfigurationInvalid - The configuration is not valid. For more information, see the description of
    the event. fleetRequestChange"""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance. This information is available only for instanceChange events."""


class EventInformationDict(TypedDict):
    event_description: NotRequired[str]
    event_sub_type: NotRequired[str]
    instance_id: NotRequired[str]
