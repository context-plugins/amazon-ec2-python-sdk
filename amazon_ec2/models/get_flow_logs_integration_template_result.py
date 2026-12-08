from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetFlowLogsIntegrationTemplateResult(SdkBaseModel):
    result: Optional[str] = Field(default=UNSET, alias="Result")
    """The generated CloudFormation template."""


class GetFlowLogsIntegrationTemplateResultDict(TypedDict):
    result: NotRequired[str]
