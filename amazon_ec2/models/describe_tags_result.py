from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_description import TagDescription, TagDescriptionDict


class DescribeTagsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    tags: Optional[list[TagDescription]] = Field(default=UNSET, alias="Tags")
    """The tags."""


class DescribeTagsResultDict(TypedDict):
    next_token: NotRequired[str]
    tags: NotRequired[list[TagDescriptionDict]]
