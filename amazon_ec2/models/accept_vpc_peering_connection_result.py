from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_peering_connection import VpcPeeringConnection, VpcPeeringConnectionDict


class AcceptVpcPeeringConnectionResult(SdkBaseModel):
    vpc_peering_connection: Optional[VpcPeeringConnection] = Field(default=UNSET, alias="VpcPeeringConnection")


class AcceptVpcPeeringConnectionResultDict(TypedDict):
    vpc_peering_connection: NotRequired[VpcPeeringConnectionDict]
