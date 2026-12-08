from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableFastSnapshotRestoreStateError(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The error code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message."""


class DisableFastSnapshotRestoreStateErrorDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
