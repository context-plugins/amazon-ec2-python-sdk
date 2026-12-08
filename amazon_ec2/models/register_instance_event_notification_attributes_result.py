from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_tag_notification_attribute import InstanceTagNotificationAttribute, InstanceTagNotificationAttributeDict


class RegisterInstanceEventNotificationAttributesResult(SdkBaseModel):
    instance_tag_attribute: Optional[InstanceTagNotificationAttribute] = Field(
        default=UNSET, alias="InstanceTagAttribute"
    )


class RegisterInstanceEventNotificationAttributesResultDict(TypedDict):
    instance_tag_attribute: NotRequired[InstanceTagNotificationAttributeDict]
