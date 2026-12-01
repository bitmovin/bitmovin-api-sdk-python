# coding: utf-8

from enum import Enum
from six import string_types, iteritems
from bitmovin_api_sdk.common.poscheck import poscheck_model
from bitmovin_api_sdk.models.bitmovin_resource import BitmovinResource
import pprint
import re
import six


class DnsMappingResponse(BitmovinResource):
    @poscheck_model
    def __init__(self,
                 id_=None,
                 name=None,
                 description=None,
                 created_at=None,
                 modified_at=None,
                 custom_data=None,
                 subdomain=None,
                 hostname=None,
                 encoding_id=None,
                 ip=None):
        # type: (string_types, string_types, string_types, datetime, datetime, dict, string_types, string_types, string_types, string_types) -> None
        super(DnsMappingResponse, self).__init__(id_=id_, name=name, description=description, created_at=created_at, modified_at=modified_at, custom_data=custom_data)

        self._subdomain = None
        self._hostname = None
        self._encoding_id = None
        self._ip = None
        self.discriminator = None

        if subdomain is not None:
            self.subdomain = subdomain
        if hostname is not None:
            self.hostname = hostname
        if encoding_id is not None:
            self.encoding_id = encoding_id
        if ip is not None:
            self.ip = ip

    @property
    def openapi_types(self):
        types = {}

        if hasattr(super(DnsMappingResponse, self), 'openapi_types'):
            types = getattr(super(DnsMappingResponse, self), 'openapi_types')

        types.update({
            'subdomain': 'string_types',
            'hostname': 'string_types',
            'encoding_id': 'string_types',
            'ip': 'string_types'
        })

        return types

    @property
    def attribute_map(self):
        attributes = {}

        if hasattr(super(DnsMappingResponse, self), 'attribute_map'):
            attributes = getattr(super(DnsMappingResponse, self), 'attribute_map')

        attributes.update({
            'subdomain': 'subdomain',
            'hostname': 'hostname',
            'encoding_id': 'encodingId',
            'ip': 'ip'
        })
        return attributes

    @property
    def subdomain(self):
        # type: () -> string_types
        """Gets the subdomain of this DnsMappingResponse.

        Subdomain used for the DNS mapping

        :return: The subdomain of this DnsMappingResponse.
        :rtype: string_types
        """
        return self._subdomain

    @subdomain.setter
    def subdomain(self, subdomain):
        # type: (string_types) -> None
        """Sets the subdomain of this DnsMappingResponse.

        Subdomain used for the DNS mapping

        :param subdomain: The subdomain of this DnsMappingResponse.
        :type: string_types
        """

        if subdomain is not None:
            if not isinstance(subdomain, string_types):
                raise TypeError("Invalid type for `subdomain`, type has to be `string_types`")

        self._subdomain = subdomain

    @property
    def hostname(self):
        # type: () -> string_types
        """Gets the hostname of this DnsMappingResponse.

        Resolved hostname for the DNS mapping

        :return: The hostname of this DnsMappingResponse.
        :rtype: string_types
        """
        return self._hostname

    @hostname.setter
    def hostname(self, hostname):
        # type: (string_types) -> None
        """Sets the hostname of this DnsMappingResponse.

        Resolved hostname for the DNS mapping

        :param hostname: The hostname of this DnsMappingResponse.
        :type: string_types
        """

        if hostname is not None:
            if not isinstance(hostname, string_types):
                raise TypeError("Invalid type for `hostname`, type has to be `string_types`")

        self._hostname = hostname

    @property
    def encoding_id(self):
        # type: () -> string_types
        """Gets the encoding_id of this DnsMappingResponse.

        ID of the encoding this DNS mapping belongs to

        :return: The encoding_id of this DnsMappingResponse.
        :rtype: string_types
        """
        return self._encoding_id

    @encoding_id.setter
    def encoding_id(self, encoding_id):
        # type: (string_types) -> None
        """Sets the encoding_id of this DnsMappingResponse.

        ID of the encoding this DNS mapping belongs to

        :param encoding_id: The encoding_id of this DnsMappingResponse.
        :type: string_types
        """

        if encoding_id is not None:
            if not isinstance(encoding_id, string_types):
                raise TypeError("Invalid type for `encoding_id`, type has to be `string_types`")

        self._encoding_id = encoding_id

    @property
    def ip(self):
        # type: () -> string_types
        """Gets the ip of this DnsMappingResponse.

        IP address that the hostname resolves to

        :return: The ip of this DnsMappingResponse.
        :rtype: string_types
        """
        return self._ip

    @ip.setter
    def ip(self, ip):
        # type: (string_types) -> None
        """Sets the ip of this DnsMappingResponse.

        IP address that the hostname resolves to

        :param ip: The ip of this DnsMappingResponse.
        :type: string_types
        """

        if ip is not None:
            if not isinstance(ip, string_types):
                raise TypeError("Invalid type for `ip`, type has to be `string_types`")

        self._ip = ip

    def to_dict(self):
        """Returns the model properties as a dict"""
        result = {}

        if hasattr(super(DnsMappingResponse, self), "to_dict"):
            result = super(DnsMappingResponse, self).to_dict()
        for attr, _ in six.iteritems(self.openapi_types):
            value = getattr(self, attr)
            if value is None:
                continue
            if isinstance(value, list):
                if len(value) == 0:
                    continue
                result[self.attribute_map.get(attr)] = [y.value if isinstance(y, Enum) else y for y in [x.to_dict() if hasattr(x, "to_dict") else x for x in value]]
            elif hasattr(value, "to_dict"):
                result[self.attribute_map.get(attr)] = value.to_dict()
            elif isinstance(value, Enum):
                result[self.attribute_map.get(attr)] = value.value
            elif isinstance(value, dict):
                result[self.attribute_map.get(attr)] = {k: (v.to_dict() if hasattr(v, "to_dict") else v) for (k, v) in value.items()}
            else:
                result[self.attribute_map.get(attr)] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        return pprint.pformat(self.to_dict())

    def __repr__(self):
        """For `print` and `pprint`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, DnsMappingResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
