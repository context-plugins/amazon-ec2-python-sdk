from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ClientData(SdkBaseModel):
    comment: Optional[str] = Field(default=UNSET, alias="Comment")
    """A user-defined comment about the disk upload."""

    upload_end: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UploadEnd")
    """The time that the disk upload ends."""

    upload_size: Optional[float] = Field(default=UNSET, alias="UploadSize")
    """The size of the uploaded disk image, in GiB."""

    upload_start: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UploadStart")
    """The time that the disk upload starts."""


class ClientDataDict(TypedDict):
    comment: NotRequired[str]
    upload_end: NotRequired[RFC3339DateTime]
    upload_size: NotRequired[float]
    upload_start: NotRequired[RFC3339DateTime]
