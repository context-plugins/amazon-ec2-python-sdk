from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestIpamResourceTag(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific
    key, regardless of the tag value."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for the tag."""


class RequestIpamResourceTagDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
