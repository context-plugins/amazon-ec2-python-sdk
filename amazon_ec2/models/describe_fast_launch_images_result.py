from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_fast_launch_images_success_item import (
    DescribeFastLaunchImagesSuccessItem,
    DescribeFastLaunchImagesSuccessItemDict,
)


class DescribeFastLaunchImagesResult(SdkBaseModel):
    fast_launch_images: Optional[list[DescribeFastLaunchImagesSuccessItem]] = Field(
        default=UNSET, alias="FastLaunchImages"
    )
    """A collection of details about the fast-launch enabled Windows images that meet the requested criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeFastLaunchImagesResultDict(TypedDict):
    fast_launch_images: NotRequired[list[DescribeFastLaunchImagesSuccessItemDict]]
    next_token: NotRequired[str]
