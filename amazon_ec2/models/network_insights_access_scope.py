from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class NetworkInsightsAccessScope(SdkBaseModel):
    network_insights_access_scope_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""

    network_insights_access_scope_arn: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAccessScopeArn")
    """The Amazon Resource Name (ARN) of the Network Access Scope."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The creation date."""

    updated_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedDate")
    """The last updated date."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""


class NetworkInsightsAccessScopeDict(TypedDict):
    network_insights_access_scope_id: NotRequired[str]
    network_insights_access_scope_arn: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    updated_date: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
