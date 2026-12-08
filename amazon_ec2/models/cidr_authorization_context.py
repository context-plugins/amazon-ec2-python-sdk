from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CidrAuthorizationContext(SdkBaseModel):
    message: str = Field(alias="Message")
    """The plain-text authorization message for the prefix and account."""

    signature: str = Field(alias="Signature")
    """The signed authorization message for the prefix and account."""


class CidrAuthorizationContextDict(TypedDict):
    message: str
    signature: str
