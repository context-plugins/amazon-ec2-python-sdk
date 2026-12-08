from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetPasswordDataResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the Windows instance."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time the data was last updated."""

    password_data: Optional[str] = Field(default=UNSET, alias="PasswordData")
    """The password of the instance. Returns an empty string if the password is not available."""


class GetPasswordDataResultDict(TypedDict):
    instance_id: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
    password_data: NotRequired[str]
