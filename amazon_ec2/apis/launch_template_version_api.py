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
from ..models.action_create_launch_template_version_request import (
    ActionCreateLaunchTemplateVersionRequest,
    ActionCreateLaunchTemplateVersionRequestDict,
)
from ..models.action_delete_launch_template_versions_request import (
    ActionDeleteLaunchTemplateVersionsRequest,
    ActionDeleteLaunchTemplateVersionsRequestDict,
)
from ..models.action_describe_launch_template_versions_request import (
    ActionDescribeLaunchTemplateVersionsRequest,
    ActionDescribeLaunchTemplateVersionsRequestDict,
)
from ..server.server import Server


class LaunchTemplateVersionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LaunchTemplateVersionApiWithRawResponse(client, server, auth)

    def create_launch_template_version(
        self,
        body: ActionCreateLaunchTemplateVersionRequest | ActionCreateLaunchTemplateVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new version of a launch template. You must specify an existing launch template, either by name or
        ID. You can determine whether the new version inherits parameters from a source version, and add or overwrite
        parameters as needed. Launch template versions are numbered in the order in which they are created. You can't
        specify, change, or replace the numbering of launch template versions. Launch templates are immutable; after you
        create a launch template, you can't modify it. Instead, you can create a new version of the launch template that
        includes the changes that you require. For more information, see Modify a launch template (manage launch
        template versions) in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_launch_template_version(body, request_options=request_options))

    def delete_launch_template_versions(
        self,
        body: ActionDeleteLaunchTemplateVersionsRequest | ActionDeleteLaunchTemplateVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more versions of a launch template. You can't delete the default version of a launch template;
        you must first assign a different version as the default. If the default version is the only version for the
        launch template, you must delete the entire launch template using DeleteLaunchTemplate. You can delete up to 200
        launch template versions in a single request. To delete more than 200 versions in a single request, use
        DeleteLaunchTemplate, which deletes the launch template and all of its versions. For more information, see
        Delete a launch template version in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_launch_template_versions(body, request_options=request_options))

    def describe_launch_template_versions(
        self,
        body: ActionDescribeLaunchTemplateVersionsRequest | ActionDescribeLaunchTemplateVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more versions of a specified launch template. You can describe all versions, individual
        versions, or a range of versions. You can also describe all the latest versions or all the default versions of
        all the launch templates in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_launch_template_versions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LaunchTemplateVersionApiWithRawResponse:
        return self._with_raw_response


class AsyncLaunchTemplateVersionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLaunchTemplateVersionApiWithRawResponse(client, server, auth)

    async def create_launch_template_version(
        self,
        body: ActionCreateLaunchTemplateVersionRequest | ActionCreateLaunchTemplateVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new version of a launch template. You must specify an existing launch template, either by name or
        ID. You can determine whether the new version inherits parameters from a source version, and add or overwrite
        parameters as needed. Launch template versions are numbered in the order in which they are created. You can't
        specify, change, or replace the numbering of launch template versions. Launch templates are immutable; after you
        create a launch template, you can't modify it. Instead, you can create a new version of the launch template that
        includes the changes that you require. For more information, see Modify a launch template (manage launch
        template versions) in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_launch_template_version(body, request_options=request_options)
        )

    async def delete_launch_template_versions(
        self,
        body: ActionDeleteLaunchTemplateVersionsRequest | ActionDeleteLaunchTemplateVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more versions of a launch template. You can't delete the default version of a launch template;
        you must first assign a different version as the default. If the default version is the only version for the
        launch template, you must delete the entire launch template using DeleteLaunchTemplate. You can delete up to 200
        launch template versions in a single request. To delete more than 200 versions in a single request, use
        DeleteLaunchTemplate, which deletes the launch template and all of its versions. For more information, see
        Delete a launch template version in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_launch_template_versions(body, request_options=request_options)
        )

    async def describe_launch_template_versions(
        self,
        body: ActionDescribeLaunchTemplateVersionsRequest | ActionDescribeLaunchTemplateVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more versions of a specified launch template. You can describe all versions, individual
        versions, or a range of versions. You can also describe all the latest versions or all the default versions of
        all the launch templates in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_launch_template_versions(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLaunchTemplateVersionApiWithRawResponse:
        return self._with_raw_response


class LaunchTemplateVersionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_launch_template_version(
        self,
        body: ActionCreateLaunchTemplateVersionRequest | ActionCreateLaunchTemplateVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new version of a launch template. You must specify an existing launch template, either by name or
        ID. You can determine whether the new version inherits parameters from a source version, and add or overwrite
        parameters as needed. Launch template versions are numbered in the order in which they are created. You can't
        specify, change, or replace the numbering of launch template versions. Launch templates are immutable; after you
        create a launch template, you can't modify it. Instead, you can create a new version of the launch template that
        includes the changes that you require. For more information, see Modify a launch template (manage launch
        template versions) in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLaunchTemplateVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLaunchTemplateVersionRequest | ActionCreateLaunchTemplateVersionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_launch_template_versions(
        self,
        body: ActionDeleteLaunchTemplateVersionsRequest | ActionDeleteLaunchTemplateVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes one or more versions of a launch template. You can't delete the default version of a launch template;
        you must first assign a different version as the default. If the default version is the only version for the
        launch template, you must delete the entire launch template using DeleteLaunchTemplate. You can delete up to 200
        launch template versions in a single request. To delete more than 200 versions in a single request, use
        DeleteLaunchTemplate, which deletes the launch template and all of its versions. For more information, see
        Delete a launch template version in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLaunchTemplateVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLaunchTemplateVersionsRequest | ActionDeleteLaunchTemplateVersionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_launch_template_versions(
        self,
        body: ActionDescribeLaunchTemplateVersionsRequest | ActionDescribeLaunchTemplateVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more versions of a specified launch template. You can describe all versions, individual
        versions, or a range of versions. You can also describe all the latest versions or all the default versions of
        all the launch templates in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLaunchTemplateVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLaunchTemplateVersionsRequest | ActionDescribeLaunchTemplateVersionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLaunchTemplateVersionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_launch_template_version(
        self,
        body: ActionCreateLaunchTemplateVersionRequest | ActionCreateLaunchTemplateVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new version of a launch template. You must specify an existing launch template, either by name or
        ID. You can determine whether the new version inherits parameters from a source version, and add or overwrite
        parameters as needed. Launch template versions are numbered in the order in which they are created. You can't
        specify, change, or replace the numbering of launch template versions. Launch templates are immutable; after you
        create a launch template, you can't modify it. Instead, you can create a new version of the launch template that
        includes the changes that you require. For more information, see Modify a launch template (manage launch
        template versions) in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLaunchTemplateVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLaunchTemplateVersionRequest | ActionCreateLaunchTemplateVersionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_launch_template_versions(
        self,
        body: ActionDeleteLaunchTemplateVersionsRequest | ActionDeleteLaunchTemplateVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes one or more versions of a launch template. You can't delete the default version of a launch template;
        you must first assign a different version as the default. If the default version is the only version for the
        launch template, you must delete the entire launch template using DeleteLaunchTemplate. You can delete up to 200
        launch template versions in a single request. To delete more than 200 versions in a single request, use
        DeleteLaunchTemplate, which deletes the launch template and all of its versions. For more information, see
        Delete a launch template version in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLaunchTemplateVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLaunchTemplateVersionsRequest | ActionDeleteLaunchTemplateVersionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_launch_template_versions(
        self,
        body: ActionDescribeLaunchTemplateVersionsRequest | ActionDescribeLaunchTemplateVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more versions of a specified launch template. You can describe all versions, individual
        versions, or a range of versions. You can also describe all the latest versions or all the default versions of
        all the launch templates in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLaunchTemplateVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLaunchTemplateVersionsRequest | ActionDescribeLaunchTemplateVersionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
