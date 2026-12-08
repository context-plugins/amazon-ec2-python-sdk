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
from ..models.action_describe_image_attribute_request import (
    ActionDescribeImageAttributeRequest,
    ActionDescribeImageAttributeRequestDict,
)
from ..models.action_modify_image_attribute_request import (
    ActionModifyImageAttributeRequest,
    ActionModifyImageAttributeRequestDict,
)
from ..models.action_reset_image_attribute_request import (
    ActionResetImageAttributeRequest,
    ActionResetImageAttributeRequestDict,
)
from ..server.server import Server


class ImageAttributeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImageAttributeApiWithRawResponse(client, server, auth)

    def describe_image_attribute(
        self,
        body: ActionDescribeImageAttributeRequest | ActionDescribeImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified AMI. You can specify only one attribute at a time. The
        order of the elements in the response, including those within nested structures, might vary. Applications should
        not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_image_attribute(body, request_options=request_options))

    def modify_image_attribute(
        self,
        body: ActionModifyImageAttributeRequest | ActionModifyImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attribute of the specified AMI. You can specify only one attribute at a time. To
        specify the attribute, you can use the Attribute parameter, or one of the following parameters: Description,
        ImdsSupport, or LaunchPermission. Images with an Amazon Web Services Marketplace product code cannot be made
        public. To enable the SriovNetSupport enhanced networking attribute of an image, enable SriovNetSupport on an
        instance and create an AMI from the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_image_attribute(body, request_options=request_options))

    def reset_image_attribute(
        self,
        body: ActionResetImageAttributeRequest | ActionResetImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resets an attribute of an AMI to its default value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_image_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImageAttributeApiWithRawResponse:
        return self._with_raw_response


class AsyncImageAttributeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImageAttributeApiWithRawResponse(client, server, auth)

    async def describe_image_attribute(
        self,
        body: ActionDescribeImageAttributeRequest | ActionDescribeImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified AMI. You can specify only one attribute at a time. The
        order of the elements in the response, including those within nested structures, might vary. Applications should
        not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_image_attribute(body, request_options=request_options))

    async def modify_image_attribute(
        self,
        body: ActionModifyImageAttributeRequest | ActionModifyImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attribute of the specified AMI. You can specify only one attribute at a time. To
        specify the attribute, you can use the Attribute parameter, or one of the following parameters: Description,
        ImdsSupport, or LaunchPermission. Images with an Amazon Web Services Marketplace product code cannot be made
        public. To enable the SriovNetSupport enhanced networking attribute of an image, enable SriovNetSupport on an
        instance and create an AMI from the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_image_attribute(body, request_options=request_options))

    async def reset_image_attribute(
        self,
        body: ActionResetImageAttributeRequest | ActionResetImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resets an attribute of an AMI to its default value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_image_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncImageAttributeApiWithRawResponse:
        return self._with_raw_response


class ImageAttributeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_image_attribute(
        self,
        body: ActionDescribeImageAttributeRequest | ActionDescribeImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified AMI. You can specify only one attribute at a time. The
        order of the elements in the response, including those within nested structures, might vary. Applications should
        not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeImageAttributeRequest | ActionDescribeImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_image_attribute(
        self,
        body: ActionModifyImageAttributeRequest | ActionModifyImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified attribute of the specified AMI. You can specify only one attribute at a time. To
        specify the attribute, you can use the Attribute parameter, or one of the following parameters: Description,
        ImdsSupport, or LaunchPermission. Images with an Amazon Web Services Marketplace product code cannot be made
        public. To enable the SriovNetSupport enhanced networking attribute of an image, enable SriovNetSupport on an
        instance and create an AMI from the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyImageAttributeRequest | ActionModifyImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reset_image_attribute(
        self,
        body: ActionResetImageAttributeRequest | ActionResetImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets an attribute of an AMI to its default value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetImageAttributeRequest | ActionResetImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncImageAttributeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_image_attribute(
        self,
        body: ActionDescribeImageAttributeRequest | ActionDescribeImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified AMI. You can specify only one attribute at a time. The
        order of the elements in the response, including those within nested structures, might vary. Applications should
        not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeImageAttributeRequest | ActionDescribeImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_image_attribute(
        self,
        body: ActionModifyImageAttributeRequest | ActionModifyImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified attribute of the specified AMI. You can specify only one attribute at a time. To
        specify the attribute, you can use the Attribute parameter, or one of the following parameters: Description,
        ImdsSupport, or LaunchPermission. Images with an Amazon Web Services Marketplace product code cannot be made
        public. To enable the SriovNetSupport enhanced networking attribute of an image, enable SriovNetSupport on an
        instance and create an AMI from the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyImageAttributeRequest | ActionModifyImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reset_image_attribute(
        self,
        body: ActionResetImageAttributeRequest | ActionResetImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets an attribute of an AMI to its default value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetImageAttributeRequest | ActionResetImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
