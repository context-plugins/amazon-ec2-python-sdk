from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ha_status import HaStatusOrStr
from .enums.sql_server_license_usage import SqlServerLicenseUsageOrStr
from .tag_model import TagModel, TagModelDict


class RegisteredInstance(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the SQL Server High Availability instance."""

    sql_server_license_usage: Optional[SqlServerLicenseUsageOrStr] = Field(default=UNSET, alias="SqlServerLicenseUsage")
    """The license type for the SQL Server license. Valid values include: full - The SQL Server High Availability
    instance is using a full SQL Server license. waived - The SQL Server High Availability instance is waived from the
    SQL Server license."""

    ha_status: Optional[HaStatusOrStr] = Field(default=UNSET, alias="HaStatus")
    """The SQL Server High Availability status of the instance. Valid values are: processing - The SQL Server High
    Availability status for the SQL Server High Availability instance is being updated. active - The SQL Server High
    Availability instance is an active node in an SQL Server High Availability cluster. standby - The SQL Server High
    Availability instance is a standby failover node in an SQL Server High Availability cluster. invalid - An error
    occurred due to misconfigured permissions, or unable to dertemine SQL Server High Availability status for the SQL
    Server High Availability instance."""

    processing_status: Optional[str] = Field(default=UNSET, alias="ProcessingStatus")
    """A brief description of the SQL Server High Availability status. If the instance is in the invalid High
    Availability status, this parameter includes the error message."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The date and time when the instance's SQL Server High Availability status was last updated, in the ISO 8601
    format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ)."""

    sql_server_credentials: Optional[str] = Field(default=UNSET, alias="SqlServerCredentials")
    """The ARN of the Secrets Manager secret containing the SQL Server access credentials for the SQL Server High
    Availability instance. If not specified, deafult local user credentials will be used by the Amazon Web Services
    Systems Manager agent."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the SQL Server High Availability instance."""


class RegisteredInstanceDict(TypedDict):
    instance_id: NotRequired[str]
    sql_server_license_usage: NotRequired[SqlServerLicenseUsageOrStr]
    ha_status: NotRequired[HaStatusOrStr]
    processing_status: NotRequired[str]
    last_updated_time: NotRequired[RFC3339DateTime]
    sql_server_credentials: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
