from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .register_instance_tag_attribute_request import (
    RegisterInstanceTagAttributeRequest,
    RegisterInstanceTagAttributeRequestDict,
)


class RegisterInstanceEventNotificationAttributesRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_tag_attribute: RegisterInstanceTagAttributeRequest = Field(alias="InstanceTagAttribute")


class RegisterInstanceEventNotificationAttributesRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    instance_tag_attribute: RegisterInstanceTagAttributeRequestDict
