from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AsnAuthorizationContext(SdkBaseModel):
    message: str = Field(alias="Message")
    """The authorization context's message."""

    signature: str = Field(alias="Signature")
    """The authorization context's signature."""


class AsnAuthorizationContextDict(TypedDict):
    message: str
    signature: str
