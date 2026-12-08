from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .peering_connection_options import PeeringConnectionOptions, PeeringConnectionOptionsDict


class ModifyVpcPeeringConnectionOptionsResult(SdkBaseModel):
    accepter_peering_connection_options: Optional[PeeringConnectionOptions] = Field(
        default=UNSET, alias="AccepterPeeringConnectionOptions"
    )
    requester_peering_connection_options: Optional[PeeringConnectionOptions] = Field(
        default=UNSET, alias="RequesterPeeringConnectionOptions"
    )


class ModifyVpcPeeringConnectionOptionsResultDict(TypedDict):
    accepter_peering_connection_options: NotRequired[PeeringConnectionOptionsDict]
    requester_peering_connection_options: NotRequired[PeeringConnectionOptionsDict]
