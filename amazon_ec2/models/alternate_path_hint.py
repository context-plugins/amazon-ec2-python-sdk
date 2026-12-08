from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlternatePathHint(SdkBaseModel):
    component_id: Optional[str] = Field(default=UNSET, alias="ComponentId")
    """The ID of the component."""

    component_arn: Optional[str] = Field(default=UNSET, alias="ComponentArn")
    """The Amazon Resource Name (ARN) of the component."""


class AlternatePathHintDict(TypedDict):
    component_id: NotRequired[str]
    component_arn: NotRequired[str]
