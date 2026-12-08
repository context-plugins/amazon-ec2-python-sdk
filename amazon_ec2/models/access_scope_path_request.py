from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .path_statement_request import PathStatementRequest, PathStatementRequestDict
from .through_resources_statement_request import ThroughResourcesStatementRequest, ThroughResourcesStatementRequestDict


class AccessScopePathRequest(SdkBaseModel):
    source: Optional[PathStatementRequest] = Field(default=UNSET, alias="Source")
    destination: Optional[PathStatementRequest] = Field(default=UNSET, alias="Destination")
    through_resources: Optional[list[ThroughResourcesStatementRequest]] = Field(default=UNSET, alias="ThroughResources")
    """The through resources."""


class AccessScopePathRequestDict(TypedDict):
    source: NotRequired[PathStatementRequestDict]
    destination: NotRequired[PathStatementRequestDict]
    through_resources: NotRequired[list[ThroughResourcesStatementRequestDict]]
