from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_statement import ResourceStatement, ResourceStatementDict


class ThroughResourcesStatement(SdkBaseModel):
    resource_statement: Optional[ResourceStatement] = Field(default=UNSET, alias="ResourceStatement")


class ThroughResourcesStatementDict(TypedDict):
    resource_statement: NotRequired[ResourceStatementDict]
