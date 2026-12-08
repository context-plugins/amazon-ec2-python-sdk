from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .register_instance_tag_attribute_request import (
    RegisterInstanceTagAttributeRequest,
    RegisterInstanceTagAttributeRequestDict,
)


class ActionRegisterInstanceEventNotificationAttributesRequest(SdkBaseModel):
    action: Literal["RegisterInstanceEventNotificationAttributes"] = Field(
        default="RegisterInstanceEventNotificationAttributes", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_tag_attribute: RegisterInstanceTagAttributeRequest = Field(alias="InstanceTagAttribute")


class ActionRegisterInstanceEventNotificationAttributesRequestDict(TypedDict):
    action: Literal["RegisterInstanceEventNotificationAttributes"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_tag_attribute: RegisterInstanceTagAttributeRequestDict
