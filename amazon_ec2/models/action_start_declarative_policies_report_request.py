from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionStartDeclarativePoliciesReportRequest(SdkBaseModel):
    action: Literal["StartDeclarativePoliciesReport"] = Field(default="StartDeclarativePoliciesReport", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    s3_bucket: str = Field(alias="S3Bucket")
    """The name of the S3 bucket where the report will be saved. The bucket must be in the same Region where the report
    generation request is made."""

    s3_prefix: Optional[str] = Field(default=UNSET, alias="S3Prefix")
    """The prefix for your S3 object."""

    target_id: str = Field(alias="TargetId")
    """The root ID, organizational unit ID, or account ID. Format: For root: r-ab12 For OU: ou-ab12-cdef1234 For
    account: 123456789012"""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply."""


class ActionStartDeclarativePoliciesReportRequestDict(TypedDict):
    action: Literal["StartDeclarativePoliciesReport"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    s3_bucket: str
    s3_prefix: NotRequired[str]
    target_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
