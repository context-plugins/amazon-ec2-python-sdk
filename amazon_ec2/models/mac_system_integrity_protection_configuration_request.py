from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.apple_internal_mac_system_integrity_protection_configuration_request import (
    AppleInternalMacSystemIntegrityProtectionConfigurationRequestOrStr,
)
from .enums.base_system_mac_system_integrity_protection_configuration_request import (
    BaseSystemMacSystemIntegrityProtectionConfigurationRequestOrStr,
)
from .enums.d_trace_restrictions_mac_system_integrity_protection_configuration_request import (
    DTraceRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr,
)
from .enums.debugging_restrictions_mac_system_integrity_protection_configuration_request import (
    DebuggingRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr,
)
from .enums.filesystem_protections_mac_system_integrity_protection_configuration_request import (
    FilesystemProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr,
)
from .enums.kext_signing_mac_system_integrity_protection_configuration_request import (
    KextSigningMacSystemIntegrityProtectionConfigurationRequestOrStr,
)
from .enums.nvram_protections_mac_system_integrity_protection_configuration_request import (
    NvramProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr,
)


class MacSystemIntegrityProtectionConfigurationRequest(SdkBaseModel):
    apple_internal: Optional[AppleInternalMacSystemIntegrityProtectionConfigurationRequestOrStr] = Field(
        default=UNSET, alias="AppleInternal"
    )
    """Enables or disables Apple Internal."""

    base_system: Optional[BaseSystemMacSystemIntegrityProtectionConfigurationRequestOrStr] = Field(
        default=UNSET, alias="BaseSystem"
    )
    """Enables or disables Base System."""

    debugging_restrictions: Optional[
        DebuggingRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr
    ] = Field(default=UNSET, alias="DebuggingRestrictions")
    """Enables or disables Debugging Restrictions."""

    d_trace_restrictions: Optional[DTraceRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr] = Field(
        default=UNSET, alias="DTraceRestrictions"
    )
    """Enables or disables Dtrace Restrictions."""

    filesystem_protections: Optional[
        FilesystemProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr
    ] = Field(default=UNSET, alias="FilesystemProtections")
    """Enables or disables Filesystem Protections."""

    kext_signing: Optional[KextSigningMacSystemIntegrityProtectionConfigurationRequestOrStr] = Field(
        default=UNSET, alias="KextSigning"
    )
    """Enables or disables Kext Signing."""

    nvram_protections: Optional[NvramProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr] = Field(
        default=UNSET, alias="NvramProtections"
    )
    """Enables or disables Nvram Protections."""


class MacSystemIntegrityProtectionConfigurationRequestDict(TypedDict):
    apple_internal: NotRequired[AppleInternalMacSystemIntegrityProtectionConfigurationRequestOrStr]
    base_system: NotRequired[BaseSystemMacSystemIntegrityProtectionConfigurationRequestOrStr]
    debugging_restrictions: NotRequired[DebuggingRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr]
    d_trace_restrictions: NotRequired[DTraceRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr]
    filesystem_protections: NotRequired[FilesystemProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr]
    kext_signing: NotRequired[KextSigningMacSystemIntegrityProtectionConfigurationRequestOrStr]
    nvram_protections: NotRequired[NvramProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr]
