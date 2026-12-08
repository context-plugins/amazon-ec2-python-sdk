from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVerifiedAccessEndpointRdsOptions(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port."""

    rds_endpoint: Optional[str] = Field(default=UNSET, alias="RdsEndpoint")
    """The RDS endpoint."""


class ModifyVerifiedAccessEndpointRdsOptionsDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    port: NotRequired[int]
    rds_endpoint: NotRequired[str]
