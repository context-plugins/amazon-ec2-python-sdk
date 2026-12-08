from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_environment import TargetEnvironmentOrStr
from .export_to_s3_task_specification import ExportToS3TaskSpecification, ExportToS3TaskSpecificationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateInstanceExportTaskRequest(SdkBaseModel):
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the export instance task during creation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the conversion task or the resource being exported. The maximum length is 255 characters."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    target_environment: TargetEnvironmentOrStr = Field(alias="TargetEnvironment")
    """The target virtualization environment."""

    export_to_s3_task: ExportToS3TaskSpecification = Field(alias="ExportToS3Task")


class CreateInstanceExportTaskRequestDict(TypedDict):
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    description: NotRequired[str]
    instance_id: str
    target_environment: TargetEnvironmentOrStr
    export_to_s3_task: ExportToS3TaskSpecificationDict
