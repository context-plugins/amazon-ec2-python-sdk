from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute import AttributeOrStr


class ActionDescribeFpgaImageAttributeRequest(SdkBaseModel):
    action: Literal["DescribeFpgaImageAttribute"] = Field(default="DescribeFpgaImageAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    fpga_image_id: str = Field(alias="FpgaImageId")
    """The ID of the AFI."""

    attribute: AttributeOrStr = Field(alias="Attribute")
    """The AFI attribute."""


class ActionDescribeFpgaImageAttributeRequestDict(TypedDict):
    action: Literal["DescribeFpgaImageAttribute"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    fpga_image_id: str
    attribute: AttributeOrStr
