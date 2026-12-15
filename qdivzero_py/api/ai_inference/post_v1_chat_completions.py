from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chat_request_envelope import ChatRequestEnvelope
from ...models.error_response import ErrorResponse
from ...models.post_v1_chat_completions_response_200 import PostV1ChatCompletionsResponse200
from ...models.post_v1_chat_completions_response_403 import PostV1ChatCompletionsResponse403
from ...models.post_v1_chat_completions_x_paranoid_mode import PostV1ChatCompletionsXParanoidMode
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ChatRequestEnvelope,
    x_firewall: str | Unset = UNSET,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ChatCompletionsXParanoidMode | Unset = PostV1ChatCompletionsXParanoidMode.REDACTED,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_firewall, Unset):
        headers["X-Firewall"] = x_firewall

    if not isinstance(x_paranoid, Unset):
        headers["x-paranoid"] = "true" if x_paranoid else "false"

    if not isinstance(x_paranoid_mode, Unset):
        headers["x-paranoid-mode"] = str(x_paranoid_mode)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/chat/completions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403 | None:
    if response.status_code == 200:
        response_200 = PostV1ChatCompletionsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1ChatCompletionsResponse403.from_dict(response.json())

        return response_403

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
) -> Response[ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ChatRequestEnvelope,
    x_firewall: str | Unset = UNSET,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ChatCompletionsXParanoidMode | Unset = PostV1ChatCompletionsXParanoidMode.REDACTED,
) -> Response[ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403]:
    r"""OpenAI-compatible chat completions

     Executes a chat completion using a managed instance or public model. Accepts Bearer access tokens or
    API keys. Supports streaming (SSE) when \"stream\": true. User content can include file parts with
    file.filename and base64 file.file_data. Accepts up to 10 documents and 50 MiB of decoded files per
    request. Extracted document text is included in the model input. The image_generation tool accepts a
    separate image model, an optional size, and an action of auto, generate, or edit. It returns images
    in choices[].message.images or choices[].delta.images on streams.

    Args:
        x_firewall (str | Unset):
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ChatCompletionsXParanoidMode | Unset):  Default:
            PostV1ChatCompletionsXParanoidMode.REDACTED.
        body (ChatRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403]
    """

    kwargs = _get_kwargs(
        body=body,
        x_firewall=x_firewall,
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
    body: ChatRequestEnvelope,
    x_firewall: str | Unset = UNSET,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ChatCompletionsXParanoidMode | Unset = PostV1ChatCompletionsXParanoidMode.REDACTED,
) -> ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403 | None:
    r"""OpenAI-compatible chat completions

     Executes a chat completion using a managed instance or public model. Accepts Bearer access tokens or
    API keys. Supports streaming (SSE) when \"stream\": true. User content can include file parts with
    file.filename and base64 file.file_data. Accepts up to 10 documents and 50 MiB of decoded files per
    request. Extracted document text is included in the model input. The image_generation tool accepts a
    separate image model, an optional size, and an action of auto, generate, or edit. It returns images
    in choices[].message.images or choices[].delta.images on streams.

    Args:
        x_firewall (str | Unset):
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ChatCompletionsXParanoidMode | Unset):  Default:
            PostV1ChatCompletionsXParanoidMode.REDACTED.
        body (ChatRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403
    """

    return sync_detailed(
        client=client,
        body=body,
        x_firewall=x_firewall,
        x_paranoid=x_paranoid,
        x_paranoid_mode=x_paranoid_mode,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ChatRequestEnvelope,
    x_firewall: str | Unset = UNSET,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ChatCompletionsXParanoidMode | Unset = PostV1ChatCompletionsXParanoidMode.REDACTED,
) -> Response[ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403]:
    r"""OpenAI-compatible chat completions

     Executes a chat completion using a managed instance or public model. Accepts Bearer access tokens or
    API keys. Supports streaming (SSE) when \"stream\": true. User content can include file parts with
    file.filename and base64 file.file_data. Accepts up to 10 documents and 50 MiB of decoded files per
    request. Extracted document text is included in the model input. The image_generation tool accepts a
    separate image model, an optional size, and an action of auto, generate, or edit. It returns images
    in choices[].message.images or choices[].delta.images on streams.

    Args:
        x_firewall (str | Unset):
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ChatCompletionsXParanoidMode | Unset):  Default:
            PostV1ChatCompletionsXParanoidMode.REDACTED.
        body (ChatRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403]
    """

    kwargs = _get_kwargs(
        body=body,
        x_firewall=x_firewall,
        x_paranoid=x_paranoid,
        x_paranoid_mode=x_paranoid_mode,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ChatRequestEnvelope,
    x_firewall: str | Unset = UNSET,
    x_paranoid: bool | Unset = False,
    x_paranoid_mode: PostV1ChatCompletionsXParanoidMode | Unset = PostV1ChatCompletionsXParanoidMode.REDACTED,
) -> ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403 | None:
    r"""OpenAI-compatible chat completions

     Executes a chat completion using a managed instance or public model. Accepts Bearer access tokens or
    API keys. Supports streaming (SSE) when \"stream\": true. User content can include file parts with
    file.filename and base64 file.file_data. Accepts up to 10 documents and 50 MiB of decoded files per
    request. Extracted document text is included in the model input. The image_generation tool accepts a
    separate image model, an optional size, and an action of auto, generate, or edit. It returns images
    in choices[].message.images or choices[].delta.images on streams.

    Args:
        x_firewall (str | Unset):
        x_paranoid (bool | Unset):  Default: False.
        x_paranoid_mode (PostV1ChatCompletionsXParanoidMode | Unset):  Default:
            PostV1ChatCompletionsXParanoidMode.REDACTED.
        body (ChatRequestEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PostV1ChatCompletionsResponse200 | PostV1ChatCompletionsResponse403
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_firewall=x_firewall,
            x_paranoid=x_paranoid,
            x_paranoid_mode=x_paranoid_mode,
        )
    ).parsed
