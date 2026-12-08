from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OperatorResponse(SdkBaseModel):
    managed: Optional[bool] = Field(default=UNSET, alias="Managed")
    """If true, the resource is managed by a service provider."""

    principal: Optional[str] = Field(default=UNSET, alias="Principal")
    """If managed is true, then the principal is returned. The principal is the service provider that manages the
    resource."""

    hidden_by_default: Optional[bool] = Field(default=UNSET, alias="HiddenByDefault")
    """If true, the resource is hidden by default based on the managed resource visibility settings for the account."""


class OperatorResponseDict(TypedDict):
    managed: NotRequired[bool]
    principal: NotRequired[str]
    hidden_by_default: NotRequired[bool]
