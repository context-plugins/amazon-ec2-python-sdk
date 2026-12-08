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
from ..models.action_create_launch_template_request import (
    ActionCreateLaunchTemplateRequest,
    ActionCreateLaunchTemplateRequestDict,
)
from ..models.action_delete_launch_template_request import (
    ActionDeleteLaunchTemplateRequest,
    ActionDeleteLaunchTemplateRequestDict,
)
from ..models.action_describe_launch_templates_request import (
    ActionDescribeLaunchTemplatesRequest,
    ActionDescribeLaunchTemplatesRequestDict,
)
from ..models.action_modify_launch_template_request import (
    ActionModifyLaunchTemplateRequest,
    ActionModifyLaunchTemplateRequestDict,
)
from ..server.server import Server


class LaunchTemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LaunchTemplatesWithRawResponse(client, server, auth)

    def create_launch_template(
        self,
        body: ActionCreateLaunchTemplateRequest | ActionCreateLaunchTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a launch template. A launch template contains the parameters to launch an instance. When you launch
        an instance using RunInstances, you can specify a launch template instead of providing the launch parameters in
        the request. For more information, see Store instance launch parameters in Amazon EC2 launch templates in the
        Amazon EC2 User Guide. To clone an existing launch template as the basis for a new launch template, use the
        Amazon EC2 console. The API, SDKs, and CLI do not support cloning a template. For more information, see Create a
        launch template from an existing launch template in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_launch_template(body, request_options=request_options))

    def delete_launch_template(
        self,
        body: ActionDeleteLaunchTemplateRequest | ActionDeleteLaunchTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a launch template. Deleting a launch template deletes all of its versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_launch_template(body, request_options=request_options))

    def describe_launch_templates(
        self,
        body: ActionDescribeLaunchTemplatesRequest | ActionDescribeLaunchTemplatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more launch templates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_launch_templates(body, request_options=request_options))

    def modify_launch_template(
        self,
        body: ActionModifyLaunchTemplateRequest | ActionModifyLaunchTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a launch template. You can specify which version of the launch template to set as the default
        version. When launching an instance, the default version applies when a launch template version is not
        specified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_launch_template(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LaunchTemplatesWithRawResponse:
        return self._with_raw_response


class AsyncLaunchTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLaunchTemplatesWithRawResponse(client, server, auth)

    async def create_launch_template(
        self,
        body: ActionCreateLaunchTemplateRequest | ActionCreateLaunchTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a launch template. A launch template contains the parameters to launch an instance. When you launch
        an instance using RunInstances, you can specify a launch template instead of providing the launch parameters in
        the request. For more information, see Store instance launch parameters in Amazon EC2 launch templates in the
        Amazon EC2 User Guide. To clone an existing launch template as the basis for a new launch template, use the
        Amazon EC2 console. The API, SDKs, and CLI do not support cloning a template. For more information, see Create a
        launch template from an existing launch template in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_launch_template(body, request_options=request_options))

    async def delete_launch_template(
        self,
        body: ActionDeleteLaunchTemplateRequest | ActionDeleteLaunchTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a launch template. Deleting a launch template deletes all of its versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_launch_template(body, request_options=request_options))

    async def describe_launch_templates(
        self,
        body: ActionDescribeLaunchTemplatesRequest | ActionDescribeLaunchTemplatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more launch templates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_launch_templates(body, request_options=request_options))

    async def modify_launch_template(
        self,
        body: ActionModifyLaunchTemplateRequest | ActionModifyLaunchTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a launch template. You can specify which version of the launch template to set as the default
        version. When launching an instance, the default version applies when a launch template version is not
        specified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_launch_template(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLaunchTemplatesWithRawResponse:
        return self._with_raw_response


class LaunchTemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_launch_template(
        self,
        body: ActionCreateLaunchTemplateRequest | ActionCreateLaunchTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a launch template. A launch template contains the parameters to launch an instance. When you launch
        an instance using RunInstances, you can specify a launch template instead of providing the launch parameters in
        the request. For more information, see Store instance launch parameters in Amazon EC2 launch templates in the
        Amazon EC2 User Guide. To clone an existing launch template as the basis for a new launch template, use the
        Amazon EC2 console. The API, SDKs, and CLI do not support cloning a template. For more information, see Create a
        launch template from an existing launch template in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLaunchTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLaunchTemplateRequest | ActionCreateLaunchTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_launch_template(
        self,
        body: ActionDeleteLaunchTemplateRequest | ActionDeleteLaunchTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a launch template. Deleting a launch template deletes all of its versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLaunchTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLaunchTemplateRequest | ActionDeleteLaunchTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_launch_templates(
        self,
        body: ActionDescribeLaunchTemplatesRequest | ActionDescribeLaunchTemplatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more launch templates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLaunchTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLaunchTemplatesRequest | ActionDescribeLaunchTemplatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_launch_template(
        self,
        body: ActionModifyLaunchTemplateRequest | ActionModifyLaunchTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a launch template. You can specify which version of the launch template to set as the default
        version. When launching an instance, the default version applies when a launch template version is not
        specified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyLaunchTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyLaunchTemplateRequest | ActionModifyLaunchTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLaunchTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_launch_template(
        self,
        body: ActionCreateLaunchTemplateRequest | ActionCreateLaunchTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a launch template. A launch template contains the parameters to launch an instance. When you launch
        an instance using RunInstances, you can specify a launch template instead of providing the launch parameters in
        the request. For more information, see Store instance launch parameters in Amazon EC2 launch templates in the
        Amazon EC2 User Guide. To clone an existing launch template as the basis for a new launch template, use the
        Amazon EC2 console. The API, SDKs, and CLI do not support cloning a template. For more information, see Create a
        launch template from an existing launch template in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLaunchTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLaunchTemplateRequest | ActionCreateLaunchTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_launch_template(
        self,
        body: ActionDeleteLaunchTemplateRequest | ActionDeleteLaunchTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a launch template. Deleting a launch template deletes all of its versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLaunchTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLaunchTemplateRequest | ActionDeleteLaunchTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_launch_templates(
        self,
        body: ActionDescribeLaunchTemplatesRequest | ActionDescribeLaunchTemplatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more launch templates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLaunchTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLaunchTemplatesRequest | ActionDescribeLaunchTemplatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_launch_template(
        self,
        body: ActionModifyLaunchTemplateRequest | ActionModifyLaunchTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a launch template. You can specify which version of the launch template to set as the default
        version. When launching an instance, the default version applies when a launch template version is not
        specified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyLaunchTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyLaunchTemplateRequest | ActionModifyLaunchTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
