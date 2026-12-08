from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Phase2EncryptionAlgorithmsListValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The encryption algorithm."""


class Phase2EncryptionAlgorithmsListValueDict(TypedDict):
    value: NotRequired[str]
