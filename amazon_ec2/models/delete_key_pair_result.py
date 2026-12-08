from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteKeyPairResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Is true if the request succeeds, and an error otherwise."""

    key_pair_id: Optional[str] = Field(default=UNSET, alias="KeyPairId")
    """The ID of the key pair."""


class DeleteKeyPairResultDict(TypedDict):
    return_: NotRequired[bool]
    key_pair_id: NotRequired[str]
