from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_resource_type_request import ResourceTypeResourceTypeRequestOrStr
from .resource_type_option import ResourceTypeOption, ResourceTypeOptionDict


class ResourceTypeRequest(SdkBaseModel):
    resource_type: Optional[ResourceTypeResourceTypeRequestOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    resource_type_options: Optional[list[ResourceTypeOption]] = Field(default=UNSET, alias="ResourceTypeOptions")
    """The options that affect the scope of the response. Valid only when ResourceType is ec2:Instance or
    ec2:LaunchTemplate."""


class ResourceTypeRequestDict(TypedDict):
    resource_type: NotRequired[ResourceTypeResourceTypeRequestOrStr]
    resource_type_options: NotRequired[list[ResourceTypeOptionDict]]
