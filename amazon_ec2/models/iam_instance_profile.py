from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamInstanceProfile(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the instance profile."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the instance profile."""


class IamInstanceProfileDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
