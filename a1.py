"""
Module for currency exchange

This module provides several string parsing functions to implement a
simple currency exchange routine using an online currency service.
The primary function in this module is exchange.

Author: Lidya Bekele (lyb4) and Riya Gupta (rg823)
Date:   09/20/24
"""
import introcs
import json


def before_space(s):
    """
    Returns a copy of s up to, but not including, the first space
    """
    return s[:s.find(" ")]


def after_space(s):
    """
    Returns a copy of s after the first space
    """
    return s[s.find(" ") +1:]


def first_inside_quotes(s):
    """
    Returns the first substring of s between two (double) quotes
    """
    index1 = s.find('"')
    index2 = s.find('"',index1+1)
    return s[index1+1:index2]


def get_src(json1):
    """
    Returns the src value in the response to a currency query. Returns empty
    string if error
    """
    index = json1.find("src") + 4
    return first_inside_quotes(json1[index:])


def get_dst(json1):
    """
    Returns the dst value in the response to a currency query.

    This function returns the empty string if the JSON response
    contains an error message.
    """
    index = json1.find("dst") + 4
    return first_inside_quotes(json1[index:])


def has_error(json1):
    """
    Returns True if the response to a currency query contains an error message.
    """
    result = str(json.loads(json1))
    return result.find("invalid") > 0


def currency_response(old, new, amt):
    """Returns a JSON string that is a response to a currency query.
    A currency query converts amt money in currency old to the currency new.
    The response should be a string of the form
    """
    return (introcs.urlread('http://cs1110.cs.cornell.edu/2024fa/a1?from=' + old
         + '&to=' + new + '&amt=' + str(amt)))


def is_currency(code):
    """Returns: True if code is a valid (3 letter code for a) currency
    It returns False otherwise.
    """
    return not has_error(currency_response(code, code, 5))


def exchange(old, new, amt):
    """Returns the amount of currency received in the given exchange.
    In this exchange, the user is changing amt money in currency
    old to the currency new. The value returned represents the
    amount in currency new. The value returned has type float."""

    return float(before_space(get_dst(currency_response(old,new,amt))))
