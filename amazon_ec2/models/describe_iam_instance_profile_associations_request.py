from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeIamInstanceProfileAssociationsRequest(SdkBaseModel):
    association_ids: Optional[list[str]] = Field(default=UNSET, alias="AssociationIds")
    """The IAM instance profile associations."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. instance-id - The ID of the instance. state - The state of the association (associating | associated
    | disassociating)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""


class DescribeIamInstanceProfileAssociationsRequestDict(TypedDict):
    association_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
