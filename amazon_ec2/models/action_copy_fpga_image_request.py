from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCopyFpgaImageRequest(SdkBaseModel):
    action: Literal["CopyFpgaImage"] = Field(default="CopyFpgaImage", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    source_fpga_image_id: str = Field(alias="SourceFpgaImageId")
    """The ID of the source AFI."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the new AFI."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the new AFI. The default is the name of the source AFI."""

    source_region: str = Field(alias="SourceRegion")
    """The Region that contains the source AFI."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""


class ActionCopyFpgaImageRequestDict(TypedDict):
    action: Literal["CopyFpgaImage"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    source_fpga_image_id: str
    description: NotRequired[str]
    name: NotRequired[str]
    source_region: str
    client_token: NotRequired[str]
