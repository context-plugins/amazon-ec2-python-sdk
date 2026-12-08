from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_usage_resource_type_request import ImageUsageResourceTypeRequest, ImageUsageResourceTypeRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateImageUsageReportRequest(SdkBaseModel):
    action: Literal["CreateImageUsageReport"] = Field(default="CreateImageUsageReport", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_id: str = Field(alias="ImageId")
    """The ID of the image to report on."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    resource_types: list[ImageUsageResourceTypeRequest] = Field(alias="ResourceTypes")
    """The resource types to include in the report."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="AccountIds")
    """The Amazon Web Services account IDs to include in the report. To include all accounts, omit this parameter."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the report on creation. The ResourceType must be set to image-usage-report; any other value
    will cause the report creation to fail. To tag a report after it has been created, see CreateTags."""


class ActionCreateImageUsageReportRequestDict(TypedDict):
    action: Literal["CreateImageUsageReport"]
    version: Literal["2016-11-15"]
    image_id: str
    dry_run: NotRequired[bool]
    resource_types: list[ImageUsageResourceTypeRequestDict]
    account_ids: NotRequired[list[str]]
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
