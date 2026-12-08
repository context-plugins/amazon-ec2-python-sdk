from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr
from .tag_model import TagModel, TagModelDict


class TagSpecification(SdkBaseModel):
    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of resource to tag on creation."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource."""


class TagSpecificationDict(TypedDict):
    resource_type: NotRequired[ResourceTypeOrStr]
    tags: NotRequired[list[TagModelDict]]
