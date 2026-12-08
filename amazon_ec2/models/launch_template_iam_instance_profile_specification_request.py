from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateIamInstanceProfileSpecificationRequest(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the instance profile."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the instance profile."""


class LaunchTemplateIamInstanceProfileSpecificationRequestDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
