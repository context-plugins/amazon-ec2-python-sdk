from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type import PrincipalTypeOrStr
from .tag_model import TagModel, TagModelDict


class AllowedPrincipal(SdkBaseModel):
    principal_type: Optional[PrincipalTypeOrStr] = Field(default=UNSET, alias="PrincipalType")
    """The type of principal."""

    principal: Optional[str] = Field(default=UNSET, alias="Principal")
    """The Amazon Resource Name (ARN) of the principal."""

    service_permission_id: Optional[str] = Field(default=UNSET, alias="ServicePermissionId")
    """The ID of the service permission."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the service."""


class AllowedPrincipalDict(TypedDict):
    principal_type: NotRequired[PrincipalTypeOrStr]
    principal: NotRequired[str]
    service_permission_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    service_id: NotRequired[str]
