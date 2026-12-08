from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledInstancesIamInstanceProfile(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN)."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name."""


class ScheduledInstancesIamInstanceProfileDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
