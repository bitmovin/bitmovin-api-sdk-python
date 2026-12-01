# coding: utf-8

from __future__ import absolute_import

from bitmovin_api_sdk.common import BaseApi, BitmovinApiLoggerBase
from bitmovin_api_sdk.common.poscheck import poscheck_except
from bitmovin_api_sdk.models.bitmovin_response import BitmovinResponse
from bitmovin_api_sdk.models.hdr10_plus_input_stream import Hdr10PlusInputStream
from bitmovin_api_sdk.models.response_envelope import ResponseEnvelope
from bitmovin_api_sdk.models.response_error import ResponseError
from bitmovin_api_sdk.encoding.encodings.input_streams.hdr10_plus.hdr10_plus_input_stream_list_query_params import Hdr10PlusInputStreamListQueryParams


class Hdr10PlusApi(BaseApi):
    @poscheck_except(2)
    def __init__(self, api_key, tenant_org_id=None, base_url=None, logger=None):
        # type: (str, str, str, BitmovinApiLoggerBase) -> None

        super(Hdr10PlusApi, self).__init__(
            api_key=api_key,
            tenant_org_id=tenant_org_id,
            base_url=base_url,
            logger=logger
        )

    def create(self, encoding_id, hdr10_plus_input_stream, **kwargs):
        # type: (string_types, Hdr10PlusInputStream, dict) -> Hdr10PlusInputStream
        """Create HDR10+ Input Stream

        :param encoding_id: Id of the encoding.
        :type encoding_id: string_types, required
        :param hdr10_plus_input_stream: The HDR10+ input stream to be created
        :type hdr10_plus_input_stream: Hdr10PlusInputStream, required
        :return: HDR10+ input stream
        :rtype: Hdr10PlusInputStream
        """

        return self.api_client.post(
            '/encoding/encodings/{encoding_id}/input-streams/hdr10-plus',
            hdr10_plus_input_stream,
            path_params={'encoding_id': encoding_id},
            type=Hdr10PlusInputStream,
            **kwargs
        )

    def delete(self, encoding_id, hdr10_plus_input_stream_id, **kwargs):
        # type: (string_types, string_types, dict) -> BitmovinResponse
        """Delete HDR10+ Input Stream

        :param encoding_id: Id of the encoding.
        :type encoding_id: string_types, required
        :param hdr10_plus_input_stream_id: Id of the HDR10+ input stream.
        :type hdr10_plus_input_stream_id: string_types, required
        :return: Id of the HDR10+ input stream
        :rtype: BitmovinResponse
        """

        return self.api_client.delete(
            '/encoding/encodings/{encoding_id}/input-streams/hdr10-plus/{hdr10_plus_input_stream_id}',
            path_params={'encoding_id': encoding_id, 'hdr10_plus_input_stream_id': hdr10_plus_input_stream_id},
            type=BitmovinResponse,
            **kwargs
        )

    def get(self, encoding_id, hdr10_plus_input_stream_id, **kwargs):
        # type: (string_types, string_types, dict) -> Hdr10PlusInputStream
        """Get HDR10+ Input Stream details

        :param encoding_id: Id of the encoding.
        :type encoding_id: string_types, required
        :param hdr10_plus_input_stream_id: Id of the HDR10+ input stream.
        :type hdr10_plus_input_stream_id: string_types, required
        :return: HDR10+ input stream
        :rtype: Hdr10PlusInputStream
        """

        return self.api_client.get(
            '/encoding/encodings/{encoding_id}/input-streams/hdr10-plus/{hdr10_plus_input_stream_id}',
            path_params={'encoding_id': encoding_id, 'hdr10_plus_input_stream_id': hdr10_plus_input_stream_id},
            type=Hdr10PlusInputStream,
            **kwargs
        )

    def list(self, encoding_id, query_params=None, **kwargs):
        # type: (string_types, Hdr10PlusInputStreamListQueryParams, dict) -> Hdr10PlusInputStream
        """List HDR10+ Input Streams

        :param encoding_id: Id of the encoding.
        :type encoding_id: string_types, required
        :param query_params: Query parameters
        :type query_params: Hdr10PlusInputStreamListQueryParams
        :return: List of HDR10+ input stream
        :rtype: Hdr10PlusInputStream
        """

        return self.api_client.get(
            '/encoding/encodings/{encoding_id}/input-streams/hdr10-plus',
            path_params={'encoding_id': encoding_id},
            query_params=query_params,
            pagination_response=True,
            type=Hdr10PlusInputStream,
            **kwargs
        )
