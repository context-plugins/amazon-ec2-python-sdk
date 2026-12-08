from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVerifiedAccessEndpointPortRange(SdkBaseModel):
    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """The start of the port range."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """The end of the port range."""


class ModifyVerifiedAccessEndpointPortRangeDict(TypedDict):
    from_port: NotRequired[int]
    to_port: NotRequired[int]
