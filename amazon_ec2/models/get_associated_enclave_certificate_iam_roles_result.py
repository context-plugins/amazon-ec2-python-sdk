from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associated_role import AssociatedRole, AssociatedRoleDict


class GetAssociatedEnclaveCertificateIamRolesResult(SdkBaseModel):
    associated_roles: Optional[list[AssociatedRole]] = Field(default=UNSET, alias="AssociatedRoles")
    """Information about the associated IAM roles."""


class GetAssociatedEnclaveCertificateIamRolesResultDict(TypedDict):
    associated_roles: NotRequired[list[AssociatedRoleDict]]
