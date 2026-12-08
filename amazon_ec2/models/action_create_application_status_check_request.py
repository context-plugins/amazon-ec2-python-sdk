from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.aggregation_variant_yksfdd import AggregationVariantYksfddOrStr
from .enums.ip_scope_variant_vbewfq import IpScopeVariantVbewfqOrStr
from .enums.ip_version_variant_vkwvrt import IpVersionVariantVkwvrtOrStr
from .enums.protocol_variant_pylpxm import ProtocolVariantPylpxmOrStr
from .health_check_path_request_object import HealthCheckPathRequestObject, HealthCheckPathRequestObjectDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateApplicationStatusCheckRequest(SdkBaseModel):
    action: Literal["CreateApplicationStatusCheck"] = Field(default="CreateApplicationStatusCheck", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    health_check_paths: Optional[list[HealthCheckPathRequestObject]] = Field(default=UNSET, alias="HealthCheckPaths")
    """The health check paths to use for the application status check. Health check paths define the network path from a
    source subnet to one or more destination subnets for cross-Availability Zone or Availability Zone to Local Zone
    health checking. If omitted, health checks are performed in the same subnet as the instance."""

    aggregation: Optional[AggregationVariantYksfddOrStr] = Field(default=UNSET, alias="Aggregation")
    """The aggregation setting for the application status check. When set to included, the result of this check
    contributes to the instance-level application status reported by DescribeApplicationStatus. When set to excluded,
    the check runs independently and does not affect the instance-level status. Valid values: included | excluded."""

    protocol: ProtocolVariantPylpxmOrStr = Field(alias="Protocol")
    """The protocol to use for the health check. Valid values: http | https."""

    port: int = Field(alias="Port")
    """The port to use for the health check. Valid values: 1 to 65535."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The URL path to use for the health check HTTP request (for example, /health or /status)."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The index of the network device to use for the health check. The value must be greater than or equal to 0."""

    ip_version: Optional[IpVersionVariantVkwvrtOrStr] = Field(default=UNSET, alias="IpVersion")
    """The IP version to use for the health check. Valid values: ipv4 and ipv6."""

    ip_scope: Optional[IpScopeVariantVbewfqOrStr] = Field(default=UNSET, alias="IpScope")
    """The IP scope to use for the health check. Valid value: private."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The interval, in seconds, between health checks. Valid value: 60."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The amount of time, in seconds, to wait for a health check response before considering it failed. Valid values: 1
    to 30. The value must be less than Interval."""

    failure_threshold: Optional[int] = Field(default=UNSET, alias="FailureThreshold")
    """The number of consecutive failed health checks before the application status is considered impaired. The value
    must be greater than 0."""

    success_threshold: Optional[int] = Field(default=UNSET, alias="SuccessThreshold")
    """The number of consecutive successful health checks before the application status is considered healthy. The value
    must be greater than 0."""

    status_code_matcher: Optional[str] = Field(default=UNSET, alias="StatusCodeMatcher")
    """The HTTP status codes that indicate a successful health check response. Specify a comma-separated list of
    individual status codes or ranges, for example, 200,202,300-399. For a range, the first value must be less than the
    second value. Maximum length: 64 characters. Default: 200."""

    initialization_grace_period_seconds: Optional[int] = Field(default=UNSET, alias="InitializationGracePeriodSeconds")
    """The number of seconds to wait before starting health checks after an instance is launched. Valid values: 1 to
    600."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the application status check."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If you retry a request with the same token, the service ignores the request but does not return an error. For
    more information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateApplicationStatusCheckRequestDict(TypedDict):
    action: Literal["CreateApplicationStatusCheck"]
    version: Literal["2016-11-15"]
    health_check_paths: NotRequired[list[HealthCheckPathRequestObjectDict]]
    aggregation: NotRequired[AggregationVariantYksfddOrStr]
    protocol: ProtocolVariantPylpxmOrStr
    port: int
    path: NotRequired[str]
    device_index: NotRequired[int]
    ip_version: NotRequired[IpVersionVariantVkwvrtOrStr]
    ip_scope: NotRequired[IpScopeVariantVbewfqOrStr]
    interval: NotRequired[int]
    timeout: NotRequired[int]
    failure_threshold: NotRequired[int]
    success_threshold: NotRequired[int]
    status_code_matcher: NotRequired[str]
    initialization_grace_period_seconds: NotRequired[int]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
