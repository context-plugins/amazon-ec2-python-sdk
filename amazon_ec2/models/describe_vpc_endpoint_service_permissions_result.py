from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allowed_principal import AllowedPrincipal, AllowedPrincipalDict


class DescribeVpcEndpointServicePermissionsResult(SdkBaseModel):
    allowed_principals: Optional[list[AllowedPrincipal]] = Field(default=UNSET, alias="AllowedPrincipals")
    """Information about the allowed principals."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVpcEndpointServicePermissionsResultDict(TypedDict):
    allowed_principals: NotRequired[list[AllowedPrincipalDict]]
    next_token: NotRequired[str]
