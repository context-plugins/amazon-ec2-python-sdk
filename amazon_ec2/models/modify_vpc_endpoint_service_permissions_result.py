from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .added_principal import AddedPrincipal, AddedPrincipalDict


class ModifyVpcEndpointServicePermissionsResult(SdkBaseModel):
    added_principals: Optional[list[AddedPrincipal]] = Field(default=UNSET, alias="AddedPrincipals")
    """Information about the added principals."""

    return_value: Optional[bool] = Field(default=UNSET, alias="ReturnValue")
    """Returns true if the request succeeds; otherwise, it returns an error."""


class ModifyVpcEndpointServicePermissionsResultDict(TypedDict):
    added_principals: NotRequired[list[AddedPrincipalDict]]
    return_value: NotRequired[bool]
