from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_delete_queued_reserved_instances_error import CodeDeleteQueuedReservedInstancesErrorOrStr


class DeleteQueuedReservedInstancesError(SdkBaseModel):
    code: Optional[CodeDeleteQueuedReservedInstancesErrorOrStr] = Field(default=UNSET, alias="Code")
    """The error code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message."""


class DeleteQueuedReservedInstancesErrorDict(TypedDict):
    code: NotRequired[CodeDeleteQueuedReservedInstancesErrorOrStr]
    message: NotRequired[str]
