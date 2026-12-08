from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type import PrincipalTypeOrStr


class AddedPrincipal(SdkBaseModel):
    principal_type: Optional[PrincipalTypeOrStr] = Field(default=UNSET, alias="PrincipalType")
    """The type of principal."""

    principal: Optional[str] = Field(default=UNSET, alias="Principal")
    """The Amazon Resource Name (ARN) of the principal."""

    service_permission_id: Optional[str] = Field(default=UNSET, alias="ServicePermissionId")
    """The ID of the service permission."""

    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the service."""


class AddedPrincipalDict(TypedDict):
    principal_type: NotRequired[PrincipalTypeOrStr]
    principal: NotRequired[str]
    service_permission_id: NotRequired[str]
    service_id: NotRequired[str]
