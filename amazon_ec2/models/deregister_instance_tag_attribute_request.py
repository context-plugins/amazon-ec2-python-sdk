from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeregisterInstanceTagAttributeRequest(SdkBaseModel):
    include_all_tags_of_instance: Optional[bool] = Field(default=UNSET, alias="IncludeAllTagsOfInstance")
    """Indicates whether to deregister all tag keys in the current Region. Specify false to deregister all tag keys."""

    instance_tag_keys: Optional[list[str]] = Field(default=UNSET, alias="InstanceTagKeys")
    """Information about the tag keys to deregister."""


class DeregisterInstanceTagAttributeRequestDict(TypedDict):
    include_all_tags_of_instance: NotRequired[bool]
    instance_tag_keys: NotRequired[list[str]]
