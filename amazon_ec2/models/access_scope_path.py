from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .path_statement import PathStatement, PathStatementDict
from .through_resources_statement import ThroughResourcesStatement, ThroughResourcesStatementDict


class AccessScopePath(SdkBaseModel):
    source: Optional[PathStatement] = Field(default=UNSET, alias="Source")
    destination: Optional[PathStatement] = Field(default=UNSET, alias="Destination")
    through_resources: Optional[list[ThroughResourcesStatement]] = Field(default=UNSET, alias="ThroughResources")
    """The through resources."""


class AccessScopePathDict(TypedDict):
    source: NotRequired[PathStatementDict]
    destination: NotRequired[PathStatementDict]
    through_resources: NotRequired[list[ThroughResourcesStatementDict]]
