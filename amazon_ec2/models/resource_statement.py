from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceStatement(SdkBaseModel):
    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """The resources."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """The resource types."""


class ResourceStatementDict(TypedDict):
    resources: NotRequired[list[str]]
    resource_types: NotRequired[list[str]]
