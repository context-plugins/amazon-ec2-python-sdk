from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_statement_request import ResourceStatementRequest, ResourceStatementRequestDict


class ThroughResourcesStatementRequest(SdkBaseModel):
    resource_statement: Optional[ResourceStatementRequest] = Field(default=UNSET, alias="ResourceStatement")


class ThroughResourcesStatementRequestDict(TypedDict):
    resource_statement: NotRequired[ResourceStatementRequestDict]
