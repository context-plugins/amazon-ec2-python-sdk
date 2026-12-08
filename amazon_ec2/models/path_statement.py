from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .packet_header_statement import PacketHeaderStatement, PacketHeaderStatementDict
from .resource_statement import ResourceStatement, ResourceStatementDict


class PathStatement(SdkBaseModel):
    packet_header_statement: Optional[PacketHeaderStatement] = Field(default=UNSET, alias="PacketHeaderStatement")
    resource_statement: Optional[ResourceStatement] = Field(default=UNSET, alias="ResourceStatement")


class PathStatementDict(TypedDict):
    packet_header_statement: NotRequired[PacketHeaderStatementDict]
    resource_statement: NotRequired[ResourceStatementDict]
