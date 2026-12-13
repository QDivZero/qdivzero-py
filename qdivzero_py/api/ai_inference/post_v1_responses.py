from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.post_v1_responses_response_200 import PostV1ResponsesResponse200
from ...models.post_v1_responses_x_paranoid_mode import PostV1ResponsesXParanoidMode
from ...models.responses_request_envelope import ResponsesRequestEnvelope
from ...types import Response, Unset


def _get_kwargs(
    *,
    body: ResponsesRequestEnvelope,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ResponsesXParanoidMode | Unset = PostV1ResponsesXParanoidMode.REDACTED,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_paranoid, Unset):
        headers["x-paranoid"] = "true" if x_paranoid else "false"

    if not isinstance(x_paranoid_mode, Unset):
        headers["x-paranoid-mode"] = str(x_paranoid_mode)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/responses",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PostV1ResponsesResponse200 | None:
    if response.status_code == 200:
        response_200 = PostV1ResponsesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 502:
        response_502 = ErrorResponse.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ErrorResponse.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | PostV1ResponsesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ResponsesRequestEnvelope,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ResponsesXParanoidMode | Unset = PostV1ResponsesXParanoidMode.REDACTED,
) -> Response[ErrorResponse | PostV1ResponsesResponse200]:
    r"""OpenAI-compatible Responses API

     Executes a Responses API request using a managed instance or public model. Accepts Bearer access
    tokens or API keys. Supports streaming (SSE) when \"stream\": true. User message content can include
    input_file parts with filename and base64 file_data. Accepts up to 10 documents and 50 MiB of
    decoded files per request. Extracted document text is included in the model input. The
    image_generation tool accepts a separate image model, an optional size, and an action of auto,
    generate, or edit. It returns an image_generation_call output item with a Base64 result.

    Args:
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ResponsesXParanoidMode | Unset):  Default:
            PostV1ResponsesXParanoidMode.REDACTED.
        body (ResponsesRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PostV1ResponsesResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
        x_paranoid=x_paranoid,
        x_paranoid_mode=x_paranoid_mode,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ResponsesRequestEnvelope,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ResponsesXParanoidMode | Unset = PostV1ResponsesXParanoidMode.REDACTED,
) -> ErrorResponse | PostV1ResponsesResponse200 | None:
    r"""OpenAI-compatible Responses API

     Executes a Responses API request using a managed instance or public model. Accepts Bearer access
    tokens or API keys. Supports streaming (SSE) when \"stream\": true. User message content can include
    input_file parts with filename and base64 file_data. Accepts up to 10 documents and 50 MiB of
    decoded files per request. Extracted document text is included in the model input. The
    image_generation tool accepts a separate image model, an optional size, and an action of auto,
    generate, or edit. It returns an image_generation_call output item with a Base64 result.

    Args:
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ResponsesXParanoidMode | Unset):  Default:
            PostV1ResponsesXParanoidMode.REDACTED.
        body (ResponsesRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PostV1ResponsesResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
        x_paranoid=x_paranoid,
        x_paranoid_mode=x_paranoid_mode,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ResponsesRequestEnvelope,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ResponsesXParanoidMode | Unset = PostV1ResponsesXParanoidMode.REDACTED,
) -> Response[ErrorResponse | PostV1ResponsesResponse200]:
    r"""OpenAI-compatible Responses API

     Executes a Responses API request using a managed instance or public model. Accepts Bearer access
    tokens or API keys. Supports streaming (SSE) when \"stream\": true. User message content can include
    input_file parts with filename and base64 file_data. Accepts up to 10 documents and 50 MiB of
    decoded files per request. Extracted document text is included in the model input. The
    image_generation tool accepts a separate image model, an optional size, and an action of auto,
    generate, or edit. It returns an image_generation_call output item with a Base64 result.

    Args:
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ResponsesXParanoidMode | Unset):  Default:
            PostV1ResponsesXParanoidMode.REDACTED.
        body (ResponsesRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PostV1ResponsesResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
        x_paranoid=x_paranoid,
        x_paranoid_mode=x_paranoid_mode,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ResponsesRequestEnvelope,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ResponsesXParanoidMode | Unset = PostV1ResponsesXParanoidMode.REDACTED,
) -> ErrorResponse | PostV1ResponsesResponse200 | None:
    r"""OpenAI-compatible Responses API

     Executes a Responses API request using a managed instance or public model. Accepts Bearer access
    tokens or API keys. Supports streaming (SSE) when \"stream\": true. User message content can include
    input_file parts with filename and base64 file_data. Accepts up to 10 documents and 50 MiB of
    decoded files per request. Extracted document text is included in the model input. The
    image_generation tool accepts a separate image model, an optional size, and an action of auto,
    generate, or edit. It returns an image_generation_call output item with a Base64 result.

    Args:
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ResponsesXParanoidMode | Unset):  Default:
            PostV1ResponsesXParanoidMode.REDACTED.
        body (ResponsesRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PostV1ResponsesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_paranoid=x_paranoid,
            x_paranoid_mode=x_paranoid_mode,
        )
    ).parsed
