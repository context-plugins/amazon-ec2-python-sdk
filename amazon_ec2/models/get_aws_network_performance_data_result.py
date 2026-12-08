from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_response import DataResponse, DataResponseDict


class GetAwsNetworkPerformanceDataResult(SdkBaseModel):
    data_responses: Optional[list[DataResponse]] = Field(default=UNSET, alias="DataResponses")
    """The list of data responses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetAwsNetworkPerformanceDataResultDict(TypedDict):
    data_responses: NotRequired[list[DataResponseDict]]
    next_token: NotRequired[str]
