from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_criterion_request import ImageCriterionRequest, ImageCriterionRequestDict


class ActionReplaceImageCriteriaInAllowedImagesSettingsRequest(SdkBaseModel):
    action: Literal["ReplaceImageCriteriaInAllowedImagesSettings"] = Field(
        default="ReplaceImageCriteriaInAllowedImagesSettings", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_criteria: Optional[list[ImageCriterionRequest]] = Field(default=UNSET, alias="ImageCriteria")
    """The list of criteria that are evaluated to determine whether AMIs are discoverable and usable in the account in
    the specified Amazon Web Services Region."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionReplaceImageCriteriaInAllowedImagesSettingsRequestDict(TypedDict):
    action: Literal["ReplaceImageCriteriaInAllowedImagesSettings"]
    version: Literal["2016-11-15"]
    image_criteria: NotRequired[list[ImageCriterionRequestDict]]
    dry_run: NotRequired[bool]
