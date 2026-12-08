from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_by import ManagedByOrStr
from .image_criterion import ImageCriterion, ImageCriterionDict


class GetAllowedImagesSettingsResult(SdkBaseModel):
    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the Allowed AMIs setting at the account level in the specified Amazon Web Services Region.
    Possible values: disabled: All AMIs are allowed. audit-mode: All AMIs are allowed, but the ImageAllowed field is set
    to true if the AMI would be allowed with the current list of criteria if allowed AMIs was enabled. enabled: Only
    AMIs matching the image criteria are discoverable and available for use."""

    image_criteria: Optional[list[ImageCriterion]] = Field(default=UNSET, alias="ImageCriteria")
    """The list of criteria for images that are discoverable and usable in the account in the specified Amazon Web
    Services Region."""

    managed_by: Optional[ManagedByOrStr] = Field(default=UNSET, alias="ManagedBy")
    """The entity that manages the Allowed AMIs settings. Possible values include: account - The Allowed AMIs settings
    is managed by the account. declarative-policy - The Allowed AMIs settings is managed by a declarative policy and
    can't be modified by the account."""


class GetAllowedImagesSettingsResultDict(TypedDict):
    state: NotRequired[str]
    image_criteria: NotRequired[list[ImageCriterionDict]]
    managed_by: NotRequired[ManagedByOrStr]
