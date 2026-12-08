from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateTagsRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    resources: list[str] = Field(alias="Resources")
    """The IDs of the resources, separated by spaces. Constraints: Up to 1000 resource IDs. We recommend breaking up
    this request into smaller batches."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags. The value parameter is required, but if you don't want the tag to have a value, specify the parameter
    with no value, and we set the value to an empty string."""


class CreateTagsRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    resources: list[str]
    tags: list[TagModelDict]
