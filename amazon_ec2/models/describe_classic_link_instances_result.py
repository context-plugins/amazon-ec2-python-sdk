from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classic_link_instance import ClassicLinkInstance, ClassicLinkInstanceDict


class DescribeClassicLinkInstancesResult(SdkBaseModel):
    instances: Optional[list[ClassicLinkInstance]] = Field(default=UNSET, alias="Instances")
    """Information about one or more linked EC2-Classic instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeClassicLinkInstancesResultDict(TypedDict):
    instances: NotRequired[list[ClassicLinkInstanceDict]]
    next_token: NotRequired[str]
