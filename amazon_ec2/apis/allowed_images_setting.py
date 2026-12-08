from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_disable_allowed_images_settings_request import (
    ActionDisableAllowedImagesSettingsRequest,
    ActionDisableAllowedImagesSettingsRequestDict,
)
from ..models.action_enable_allowed_images_settings_request import (
    ActionEnableAllowedImagesSettingsRequest,
    ActionEnableAllowedImagesSettingsRequestDict,
)
from ..models.action_get_allowed_images_settings_request import (
    ActionGetAllowedImagesSettingsRequest,
    ActionGetAllowedImagesSettingsRequestDict,
)
from ..server.server import Server


class AllowedImagesSetting:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AllowedImagesSettingWithRawResponse(client, server, auth)

    def disable_allowed_images_settings(
        self,
        body: ActionDisableAllowedImagesSettingsRequest | ActionDisableAllowedImagesSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Allowed AMIs for your account in the specified Amazon Web Services Region. When set to disabled, the
        image criteria in your Allowed AMIs settings do not apply, and no restrictions are placed on AMI discoverability
        or usage. Users in your account can launch instances using any public AMI or AMI shared with your account. The
        Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the
        AMIs created by your account will always be discoverable and usable by users in your account. For more
        information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_allowed_images_settings(body, request_options=request_options))

    def enable_allowed_images_settings(
        self,
        body: ActionEnableAllowedImagesSettingsRequest | ActionEnableAllowedImagesSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Allowed AMIs for your account in the specified Amazon Web Services Region. Two values are accepted:
        enabled: The image criteria in your Allowed AMIs settings are applied. As a result, only AMIs matching these
        criteria are discoverable and can be used by your account to launch instances. audit-mode: The image criteria in
        your Allowed AMIs settings are not applied. No restrictions are placed on AMI discoverability or usage. Users in
        your account can launch instances using any public AMI or AMI shared with your account. The purpose of
        audit-mode is to indicate which AMIs will be affected when Allowed AMIs is enabled. In audit-mode, each AMI
        displays either "ImageAllowed": true or "ImageAllowed": false to indicate whether the AMI will be discoverable
        and available to users in the account when Allowed AMIs is enabled. The Allowed AMIs feature does not restrict
        the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always
        be discoverable and usable by users in your account. For more information, see Control the discovery and use of
        AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_allowed_images_settings(body, request_options=request_options))

    def get_allowed_images_settings(
        self,
        body: ActionGetAllowedImagesSettingsRequest | ActionGetAllowedImagesSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the current state of the Allowed AMIs setting and the list of Allowed AMIs criteria at the account level
        in the specified Region. The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless
        of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in
        your account. For more information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_allowed_images_settings(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AllowedImagesSettingWithRawResponse:
        return self._with_raw_response


class AsyncAllowedImagesSetting:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAllowedImagesSettingWithRawResponse(client, server, auth)

    async def disable_allowed_images_settings(
        self,
        body: ActionDisableAllowedImagesSettingsRequest | ActionDisableAllowedImagesSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Allowed AMIs for your account in the specified Amazon Web Services Region. When set to disabled, the
        image criteria in your Allowed AMIs settings do not apply, and no restrictions are placed on AMI discoverability
        or usage. Users in your account can launch instances using any public AMI or AMI shared with your account. The
        Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the
        AMIs created by your account will always be discoverable and usable by users in your account. For more
        information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_allowed_images_settings(body, request_options=request_options)
        )

    async def enable_allowed_images_settings(
        self,
        body: ActionEnableAllowedImagesSettingsRequest | ActionEnableAllowedImagesSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Allowed AMIs for your account in the specified Amazon Web Services Region. Two values are accepted:
        enabled: The image criteria in your Allowed AMIs settings are applied. As a result, only AMIs matching these
        criteria are discoverable and can be used by your account to launch instances. audit-mode: The image criteria in
        your Allowed AMIs settings are not applied. No restrictions are placed on AMI discoverability or usage. Users in
        your account can launch instances using any public AMI or AMI shared with your account. The purpose of
        audit-mode is to indicate which AMIs will be affected when Allowed AMIs is enabled. In audit-mode, each AMI
        displays either "ImageAllowed": true or "ImageAllowed": false to indicate whether the AMI will be discoverable
        and available to users in the account when Allowed AMIs is enabled. The Allowed AMIs feature does not restrict
        the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always
        be discoverable and usable by users in your account. For more information, see Control the discovery and use of
        AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_allowed_images_settings(body, request_options=request_options)
        )

    async def get_allowed_images_settings(
        self,
        body: ActionGetAllowedImagesSettingsRequest | ActionGetAllowedImagesSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the current state of the Allowed AMIs setting and the list of Allowed AMIs criteria at the account level
        in the specified Region. The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless
        of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in
        your account. For more information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_allowed_images_settings(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAllowedImagesSettingWithRawResponse:
        return self._with_raw_response


class AllowedImagesSettingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_allowed_images_settings(
        self,
        body: ActionDisableAllowedImagesSettingsRequest | ActionDisableAllowedImagesSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables Allowed AMIs for your account in the specified Amazon Web Services Region. When set to disabled, the
        image criteria in your Allowed AMIs settings do not apply, and no restrictions are placed on AMI discoverability
        or usage. Users in your account can launch instances using any public AMI or AMI shared with your account. The
        Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the
        AMIs created by your account will always be discoverable and usable by users in your account. For more
        information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAllowedImagesSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableAllowedImagesSettingsRequest | ActionDisableAllowedImagesSettingsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_allowed_images_settings(
        self,
        body: ActionEnableAllowedImagesSettingsRequest | ActionEnableAllowedImagesSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Allowed AMIs for your account in the specified Amazon Web Services Region. Two values are accepted:
        enabled: The image criteria in your Allowed AMIs settings are applied. As a result, only AMIs matching these
        criteria are discoverable and can be used by your account to launch instances. audit-mode: The image criteria in
        your Allowed AMIs settings are not applied. No restrictions are placed on AMI discoverability or usage. Users in
        your account can launch instances using any public AMI or AMI shared with your account. The purpose of
        audit-mode is to indicate which AMIs will be affected when Allowed AMIs is enabled. In audit-mode, each AMI
        displays either "ImageAllowed": true or "ImageAllowed": false to indicate whether the AMI will be discoverable
        and available to users in the account when Allowed AMIs is enabled. The Allowed AMIs feature does not restrict
        the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always
        be discoverable and usable by users in your account. For more information, see Control the discovery and use of
        AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAllowedImagesSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableAllowedImagesSettingsRequest | ActionEnableAllowedImagesSettingsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_allowed_images_settings(
        self,
        body: ActionGetAllowedImagesSettingsRequest | ActionGetAllowedImagesSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets the current state of the Allowed AMIs setting and the list of Allowed AMIs criteria at the account level
        in the specified Region. The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless
        of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in
        your account. For more information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAllowedImagesSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAllowedImagesSettingsRequest | ActionGetAllowedImagesSettingsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAllowedImagesSettingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_allowed_images_settings(
        self,
        body: ActionDisableAllowedImagesSettingsRequest | ActionDisableAllowedImagesSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables Allowed AMIs for your account in the specified Amazon Web Services Region. When set to disabled, the
        image criteria in your Allowed AMIs settings do not apply, and no restrictions are placed on AMI discoverability
        or usage. Users in your account can launch instances using any public AMI or AMI shared with your account. The
        Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the
        AMIs created by your account will always be discoverable and usable by users in your account. For more
        information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAllowedImagesSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableAllowedImagesSettingsRequest | ActionDisableAllowedImagesSettingsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_allowed_images_settings(
        self,
        body: ActionEnableAllowedImagesSettingsRequest | ActionEnableAllowedImagesSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Allowed AMIs for your account in the specified Amazon Web Services Region. Two values are accepted:
        enabled: The image criteria in your Allowed AMIs settings are applied. As a result, only AMIs matching these
        criteria are discoverable and can be used by your account to launch instances. audit-mode: The image criteria in
        your Allowed AMIs settings are not applied. No restrictions are placed on AMI discoverability or usage. Users in
        your account can launch instances using any public AMI or AMI shared with your account. The purpose of
        audit-mode is to indicate which AMIs will be affected when Allowed AMIs is enabled. In audit-mode, each AMI
        displays either "ImageAllowed": true or "ImageAllowed": false to indicate whether the AMI will be discoverable
        and available to users in the account when Allowed AMIs is enabled. The Allowed AMIs feature does not restrict
        the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always
        be discoverable and usable by users in your account. For more information, see Control the discovery and use of
        AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAllowedImagesSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableAllowedImagesSettingsRequest | ActionEnableAllowedImagesSettingsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_allowed_images_settings(
        self,
        body: ActionGetAllowedImagesSettingsRequest | ActionGetAllowedImagesSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets the current state of the Allowed AMIs setting and the list of Allowed AMIs criteria at the account level
        in the specified Region. The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless
        of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in
        your account. For more information, see Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs in
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAllowedImagesSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAllowedImagesSettingsRequest | ActionGetAllowedImagesSettingsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
