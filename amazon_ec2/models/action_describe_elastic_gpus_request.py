from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeElasticGpusRequest(SdkBaseModel):
    action: Literal["DescribeElasticGpus"] = Field(default="DescribeElasticGpus", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    elastic_gpu_ids: Optional[list[str]] = Field(default=UNSET, alias="ElasticGpuIds")
    """The Elastic Graphics accelerator IDs."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The Availability Zone in which the Elastic Graphics accelerator resides.
    elastic-gpu-health - The status of the Elastic Graphics accelerator (OK | IMPAIRED). elastic-gpu-state - The state
    of the Elastic Graphics accelerator (ATTACHED). elastic-gpu-type - The type of Elastic Graphics accelerator; for
    example, eg1.medium. instance-id - The ID of the instance to which the Elastic Graphics accelerator is
    associated."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value. This value can be between 5 and 1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""


class ActionDescribeElasticGpusRequestDict(TypedDict):
    action: Literal["DescribeElasticGpus"]
    version: Literal["2016-11-15"]
    elastic_gpu_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
