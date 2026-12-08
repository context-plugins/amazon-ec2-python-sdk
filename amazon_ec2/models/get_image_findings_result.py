from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_finding import ImageFinding, ImageFindingDict


class GetImageFindingsResult(SdkBaseModel):
    image_findings: Optional[list[ImageFinding]] = Field(default=UNSET, alias="ImageFindings")
    """The Amazon Inspector findings for the AMI."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class GetImageFindingsResultDict(TypedDict):
    image_findings: NotRequired[list[ImageFindingDict]]
    next_token: NotRequired[str]
