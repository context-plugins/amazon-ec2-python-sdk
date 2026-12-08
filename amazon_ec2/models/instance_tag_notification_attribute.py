from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceTagNotificationAttribute(SdkBaseModel):
    instance_tag_keys: Optional[list[str]] = Field(default=UNSET, alias="InstanceTagKeys")
    """The registered tag keys."""

    include_all_tags_of_instance: Optional[bool] = Field(default=UNSET, alias="IncludeAllTagsOfInstance")
    """Indicates wheter all tag keys in the current Region are registered to appear in scheduled event notifications.
    true indicates that all tag keys in the current Region are registered."""


class InstanceTagNotificationAttributeDict(TypedDict):
    instance_tag_keys: NotRequired[list[str]]
    include_all_tags_of_instance: NotRequired[bool]
