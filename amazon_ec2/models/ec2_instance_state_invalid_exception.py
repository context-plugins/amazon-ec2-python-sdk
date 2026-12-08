from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2InstanceStateInvalidException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class Ec2InstanceStateInvalidExceptionDict(TypedDict):
    message: NotRequired[str]
