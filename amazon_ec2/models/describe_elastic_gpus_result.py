from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .elastic_gpus import ElasticGpus, ElasticGpusDict


class DescribeElasticGpusResult(SdkBaseModel):
    elastic_gpu_set: Optional[list[ElasticGpus]] = Field(default=UNSET, alias="ElasticGpuSet")
    """Information about the Elastic Graphics accelerators."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The total number of items to return. If the total number of items available is more than the value specified in
    max-items then a Next-Token will be provided in the output that you can use to resume pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeElasticGpusResultDict(TypedDict):
    elastic_gpu_set: NotRequired[list[ElasticGpusDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
