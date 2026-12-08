from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Phase1EncryptionAlgorithmsRequestListValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for the encryption algorithm."""


class Phase1EncryptionAlgorithmsRequestListValueDict(TypedDict):
    value: NotRequired[str]
