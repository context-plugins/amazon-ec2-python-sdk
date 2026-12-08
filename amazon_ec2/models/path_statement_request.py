from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .packet_header_statement_request import PacketHeaderStatementRequest, PacketHeaderStatementRequestDict
from .resource_statement_request import ResourceStatementRequest, ResourceStatementRequestDict


class PathStatementRequest(SdkBaseModel):
    packet_header_statement: Optional[PacketHeaderStatementRequest] = Field(
        default=UNSET, alias="PacketHeaderStatement"
    )
    resource_statement: Optional[ResourceStatementRequest] = Field(default=UNSET, alias="ResourceStatement")


class PathStatementRequestDict(TypedDict):
    packet_header_statement: NotRequired[PacketHeaderStatementRequestDict]
    resource_statement: NotRequired[ResourceStatementRequestDict]
