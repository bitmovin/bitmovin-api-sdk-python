# coding: utf-8

from enum import Enum
from six import string_types, iteritems
from bitmovin_api_sdk.common.poscheck import poscheck_model
import pprint
import re
import six


class AccountApiKeyCreateRequest(object):
    @poscheck_model
    def __init__(self,
                 name=None):
        # type: (string_types) -> None

        self._name = None
        self.discriminator = None

        if name is not None:
            self.name = name

    @property
    def openapi_types(self):
        types = {
            'name': 'string_types'
        }

        return types

    @property
    def attribute_map(self):
        attributes = {
            'name': 'name'
        }
        return attributes

    @property
    def name(self):
        # type: () -> string_types
        """Gets the name of this AccountApiKeyCreateRequest.

        Optional human-readable name of the API key, e.g. to tell keys apart in the dashboard. Allowed characters are ASCII letters, digits, spaces and `_ - . , : ( ) # / @ +`. The name must not start with `+`, `-` or `@` (leading spaces are ignored for this check). Leading and trailing whitespace is trimmed and a blank name is treated as no name. Names do not have to be unique and cannot be changed after the API key has been created. An invalid name results in a `400 Bad Request`.

        :return: The name of this AccountApiKeyCreateRequest.
        :rtype: string_types
        """
        return self._name

    @name.setter
    def name(self, name):
        # type: (string_types) -> None
        """Sets the name of this AccountApiKeyCreateRequest.

        Optional human-readable name of the API key, e.g. to tell keys apart in the dashboard. Allowed characters are ASCII letters, digits, spaces and `_ - . , : ( ) # / @ +`. The name must not start with `+`, `-` or `@` (leading spaces are ignored for this check). Leading and trailing whitespace is trimmed and a blank name is treated as no name. Names do not have to be unique and cannot be changed after the API key has been created. An invalid name results in a `400 Bad Request`.

        :param name: The name of this AccountApiKeyCreateRequest.
        :type: string_types
        """

        if name is not None:
            if name is not None and len(name) > 255:
                raise ValueError("Invalid value for `name`, length must be less than or equal to `255`")
            if name is not None and not re.search('^ *([A-Za-z0-9_.,:()#/][A-Za-z0-9 _\\-.,:()#/@+]*)?$', name):
                raise ValueError("Invalid value for `name`, must be a follow pattern or equal to `^ *([A-Za-z0-9_.,:()#/][A-Za-z0-9 _\\-.,:()#/@+]*)?$`")
            if not isinstance(name, string_types):
                raise TypeError("Invalid type for `name`, type has to be `string_types`")

        self._name = name

    def to_dict(self):
        """Returns the model properties as a dict"""
        result = {}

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
        if not isinstance(other, AccountApiKeyCreateRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
