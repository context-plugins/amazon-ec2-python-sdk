from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_without_description import AttributeWithoutDescriptionOrStr


class ResetFpgaImageAttributeRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    fpga_image_id: str = Field(alias="FpgaImageId")
    """The ID of the AFI."""

    attribute: Optional[AttributeWithoutDescriptionOrStr] = Field(default=UNSET, alias="Attribute")
    """The attribute."""


class ResetFpgaImageAttributeRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    fpga_image_id: str
    attribute: NotRequired[AttributeWithoutDescriptionOrStr]
