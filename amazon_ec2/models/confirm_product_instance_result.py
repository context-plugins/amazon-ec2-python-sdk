from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfirmProductInstanceResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """The return value of the request. Returns true if the specified product code is owned by the requester and
    associated with the specified instance."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the instance owner. This is only present if the product code is attached to
    the instance."""


class ConfirmProductInstanceResultDict(TypedDict):
    return_: NotRequired[bool]
    owner_id: NotRequired[str]
