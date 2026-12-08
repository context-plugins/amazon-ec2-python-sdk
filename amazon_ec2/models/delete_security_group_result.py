from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSecurityGroupResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, returns an error."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the deleted security group."""


class DeleteSecurityGroupResultDict(TypedDict):
    return_: NotRequired[bool]
    group_id: NotRequired[str]
