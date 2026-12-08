from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OperatorRequest(SdkBaseModel):
    principal: Optional[str] = Field(default=UNSET, alias="Principal")
    """The service provider that manages the resource."""


class OperatorRequestDict(TypedDict):
    principal: NotRequired[str]
