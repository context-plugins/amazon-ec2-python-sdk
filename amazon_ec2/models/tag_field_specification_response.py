from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_instance import ResourceTypeInstanceOrStr


class TagFieldSpecificationResponse(SdkBaseModel):
    resource_type: Optional[ResourceTypeInstanceOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type for the tag keys associated with the Flow Logs Amazon EC2 Tags feature fields in your custom
    log format."""

    tag_keys: Optional[list[str]] = Field(default=UNSET, alias="TagKeys")
    """The tag keys on your tagged resources to be displayed by the Flow Logs Amazon EC2 Tags feature fields in your
    custom log format."""


class TagFieldSpecificationResponseDict(TypedDict):
    resource_type: NotRequired[ResourceTypeInstanceOrStr]
    tag_keys: NotRequired[list[str]]
