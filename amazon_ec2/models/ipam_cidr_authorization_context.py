from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamCidrAuthorizationContext(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The plain-text authorization message for the prefix and account."""

    signature: Optional[str] = Field(default=UNSET, alias="Signature")
    """The signed authorization message for the prefix and account."""


class IpamCidrAuthorizationContextDict(TypedDict):
    message: NotRequired[str]
    signature: NotRequired[str]
