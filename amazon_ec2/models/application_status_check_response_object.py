from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .custom_tag_key_value_response_pair import CustomTagKeyValueResponsePair, CustomTagKeyValueResponsePairDict
from .enums.aggregation import AggregationOrStr
from .enums.ip_scope import IpScopeOrStr
from .enums.ip_version import IpVersionOrStr
from .enums.protocol import ProtocolOrStr
from .health_check_path_response_object import HealthCheckPathResponseObject, HealthCheckPathResponseObjectDict
from .tag_model import TagModel, TagModelDict


class ApplicationStatusCheckResponseObject(SdkBaseModel):
    application_status_check_id: Optional[str] = Field(default=UNSET, alias="ApplicationStatusCheckId")
    """The ID of the application status check."""

    aggregation: Optional[AggregationOrStr] = Field(default=UNSET, alias="Aggregation")
    """The aggregation setting for the application status check. When set to included, the result of this check
    contributes to the instance-level application status. When set to excluded, the check runs independently and does
    not affect the instance-level status."""

    health_check_paths: Optional[list[HealthCheckPathResponseObject]] = Field(default=UNSET, alias="HealthCheckPaths")
    """The health check paths for the application status check."""

    protocol: Optional[ProtocolOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol used for the health check."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port used for the health check."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The URL path used for the health check HTTP request."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The index of the network device used for the health check. The value is greater than or equal to 0."""

    ip_version: Optional[IpVersionOrStr] = Field(default=UNSET, alias="IpVersion")
    """The IP version used for the health check."""

    ip_scope: Optional[IpScopeOrStr] = Field(default=UNSET, alias="IpScope")
    """The IP scope used for the health check."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The interval, in seconds, between health checks. Valid value: 60."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The amount of time, in seconds, to wait for a health check response. Valid values: 1 to 30."""

    failure_threshold: Optional[int] = Field(default=UNSET, alias="FailureThreshold")
    """The number of consecutive failed health checks before the application status is considered impaired. The value
    must be greater than 0."""

    success_threshold: Optional[int] = Field(default=UNSET, alias="SuccessThreshold")
    """The number of consecutive successful health checks before the application status is considered healthy. The value
    must be greater than 0."""

    status_code_matcher: Optional[str] = Field(default=UNSET, alias="StatusCodeMatcher")
    """The comma-separated list of individual HTTP status codes or ranges that indicate a successful health check
    response."""

    initialization_grace_period_seconds: Optional[int] = Field(default=UNSET, alias="InitializationGracePeriodSeconds")
    """The number of seconds to wait before starting health checks after an instance is launched. Valid values: 1 to
    600."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The date and time when the application status check was last updated."""

    target_tag_associations: Optional[list[CustomTagKeyValueResponsePair]] = Field(
        default=UNSET, alias="TargetTagAssociations"
    )
    """The tags associated with the application status check. Instances with these tags are automatically monitored by
    this check."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the application status check."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The date and time when the application status check was created."""

    modify_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ModifyTime")
    """The date and time when the application status check was last modified."""

    deletion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeletionTime")
    """The date and time when the application status check was deleted."""


class ApplicationStatusCheckResponseObjectDict(TypedDict):
    application_status_check_id: NotRequired[str]
    aggregation: NotRequired[AggregationOrStr]
    health_check_paths: NotRequired[list[HealthCheckPathResponseObjectDict]]
    protocol: NotRequired[ProtocolOrStr]
    port: NotRequired[int]
    path: NotRequired[str]
    device_index: NotRequired[int]
    ip_version: NotRequired[IpVersionOrStr]
    ip_scope: NotRequired[IpScopeOrStr]
    interval: NotRequired[int]
    timeout: NotRequired[int]
    failure_threshold: NotRequired[int]
    success_threshold: NotRequired[int]
    status_code_matcher: NotRequired[str]
    initialization_grace_period_seconds: NotRequired[int]
    last_updated_at: NotRequired[RFC3339DateTime]
    target_tag_associations: NotRequired[list[CustomTagKeyValueResponsePairDict]]
    tags: NotRequired[list[TagModelDict]]
    creation_time: NotRequired[RFC3339DateTime]
    modify_time: NotRequired[RFC3339DateTime]
    deletion_time: NotRequired[RFC3339DateTime]
