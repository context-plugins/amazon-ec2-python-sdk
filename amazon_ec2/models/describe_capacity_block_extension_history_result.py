from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_block_extension import CapacityBlockExtension, CapacityBlockExtensionDict


class DescribeCapacityBlockExtensionHistoryResult(SdkBaseModel):
    capacity_block_extensions: Optional[list[CapacityBlockExtension]] = Field(
        default=UNSET, alias="CapacityBlockExtensions"
    )
    """Describes one or more of your Capacity Block extensions. The results describe only the Capacity Block extensions
    in the Amazon Web Services Region that you're currently using."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityBlockExtensionHistoryResultDict(TypedDict):
    capacity_block_extensions: NotRequired[list[CapacityBlockExtensionDict]]
    next_token: NotRequired[str]
