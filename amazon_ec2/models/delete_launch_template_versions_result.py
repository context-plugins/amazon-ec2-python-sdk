from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_launch_template_versions_response_error_item import (
    DeleteLaunchTemplateVersionsResponseErrorItem,
    DeleteLaunchTemplateVersionsResponseErrorItemDict,
)
from .delete_launch_template_versions_response_success_item import (
    DeleteLaunchTemplateVersionsResponseSuccessItem,
    DeleteLaunchTemplateVersionsResponseSuccessItemDict,
)


class DeleteLaunchTemplateVersionsResult(SdkBaseModel):
    successfully_deleted_launch_template_versions: Optional[
        list[DeleteLaunchTemplateVersionsResponseSuccessItem]
    ] = Field(default=UNSET, alias="SuccessfullyDeletedLaunchTemplateVersions")
    """Information about the launch template versions that were successfully deleted."""

    unsuccessfully_deleted_launch_template_versions: Optional[
        list[DeleteLaunchTemplateVersionsResponseErrorItem]
    ] = Field(default=UNSET, alias="UnsuccessfullyDeletedLaunchTemplateVersions")
    """Information about the launch template versions that could not be deleted."""


class DeleteLaunchTemplateVersionsResultDict(TypedDict):
    successfully_deleted_launch_template_versions: NotRequired[
        list[DeleteLaunchTemplateVersionsResponseSuccessItemDict]
    ]
    unsuccessfully_deleted_launch_template_versions: NotRequired[
        list[DeleteLaunchTemplateVersionsResponseErrorItemDict]
    ]
