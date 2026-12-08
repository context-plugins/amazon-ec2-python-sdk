from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendSerialConsoleSshPublicKeyResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="RequestId")
    """The ID of the request. Please provide this ID when contacting AWS Support for assistance."""

    success: Optional[bool] = Field(default=UNSET, alias="Success")
    """Is true if the request succeeds and an error otherwise."""


class SendSerialConsoleSshPublicKeyResponseDict(TypedDict):
    request_id: NotRequired[str]
    success: NotRequired[bool]
