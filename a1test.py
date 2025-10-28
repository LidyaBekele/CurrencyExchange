"""
Test script for module a1

When run as a script, this module invokes several procedures that
test the various functions in the module a1.

Author: Lidya Bekele (lyb4) and Riya Gupta (rg823)
Date:   09/20/24
"""
import introcs
import a1

# TEST PROCEDURE
def testA():
    """
    Test procedure for Part A
    """
    # Multiple spaces test (expected, input)
    introcs.assert_equals("Narnia", a1.before_space("Narnia World Yay"))
    # One space test
    introcs.assert_equals("", a1.before_space(" Sigma"))
    # Consecutive spaces test
    introcs.assert_equals("I", a1.before_space("I  love  sushi"))
    # Space at end test
    introcs.assert_equals("SunshineandRainbows",
        a1.before_space("SunshineandRainbows "))


    # Multiple spaces test
    introcs.assert_equals("World Yay", a1.after_space("Narnia World Yay"))
    # One space test
    introcs.assert_equals("Sigma", a1.after_space(" Sigma"))
    # Consecutive spaces test
    introcs.assert_equals(" love  sushi", a1.after_space("I  love  sushi"))
    # Space at end test
    introcs.assert_equals("", a1.after_space("SunshineandRainbows "))

    print("All A tests have passed! Yay!")

    # Tests for first_inside_quotes

    # One word inside quotes test
    introcs.assert_equals("Rizz", a1.first_inside_quotes('"Rizz" Riya'))
    # Multiple words inside quotes test
    introcs.assert_equals("Sour patch kid",
        a1.first_inside_quotes('It is called a "Sour patch kid"'))
    # Empty quotes test
    introcs.assert_equals("", a1.first_inside_quotes('This is fun ""'))
    # Special characters in quotes test
    introcs.assert_equals("R!y@", a1.first_inside_quotes('I love "R!y@"'))

def testB():
    """
    Test procedure for Part B
    """

    #Tests the source currencey and amount for Bitcoin
    introcs.assert_equals('1 Bitcoin', a1.get_src(
    '{ "src":"1 Bitcoin", "dst":"9916.0137 Euros", "valid":true, "err":"" }'))

    #Tests the source currencey and amount for Japanese Yen
    introcs.assert_equals('1 Japanese Yen', a1.get_src(
    '{ "src":"1 Japanese Yen", "dst":"0.0063346095753275 Euros", "valid":true, "err":"" }'))

    #Tests the exchance currency and amount for Euros
    introcs.assert_equals('9916.0137 Euros', a1.get_dst(
    '{ "src":"1 Bitcoin", "dst":"9916.0137 Euros", "valid":true, "err":"" }'))

    # Test for error-filled JSON where src is invalid
    introcs.assert_equals("", a1.get_src(
    '{ "src":"", "dst":"9916.0137 Euros", "valid":false, "err":"Invalid src currency" }'))

    # Test for error-filled JSON where dst is invalid
    introcs.assert_equals("1 Bitcoin", a1.get_src(
    '{ "src":"1 Bitcoin", "dst":"", "valid":false, "err":"Invalid dst currency" }'))

    # Test for error-filled JSON where src is invalid
    introcs.assert_equals("", a1.get_dst(
    '{ "src":"", "dst":"", "valid":false, "err":"Source currency code is invalid." }'))

    # Test for error-filled JSON where dst is invalid
    introcs.assert_equals("", a1.get_dst(
    '{ "src":"1 Bitcoin", "dst":"", "valid":false, "err":"Invalid dst currency" }'))

    # Test for when both src and dst are invalid
    introcs.assert_equals("", a1.get_src(
    '{ "src":"", "dst":"", "valid":false, "err":"Both src and dst are invalid" }'))

    #Tests the exchance currency and amount for Australian Dollars
    introcs.assert_equals('45037.710404076 Euros', a1.get_dst(
    '{ "src":"20 Gold Ounces", "dst":"45037.710404076 Euros", "valid":true, "err":"" }'))

    #Tests validity of an invalid source
    introcs.assert_equals(True, a1.has_error(
    '{ "src":"", "dst":"", "valid":false, "err":"Currency amount is invalid." }'))

    #Tests validity of a valid source
    introcs.assert_equals(False, a1.has_error(
    '{ "src":"1 Bitcoin", "dst":"9916.0137 Euros", "valid":true, "err":"" }'))

    print("All B tests have passed! Yay!")


def testC():
    """
    Test procedure for Part C
    """

    #Tests JSON response to exchange between Euros and Cuban Pesos
    introcs.assert_equals(
    '{ "src":"20 Euros", "dst":"571.14339580792 Cuban Pesos", "valid":true, "err":"" }',
    a1.currency_response('EUR', 'CUP', 20.0))

    #Tests JSON response to exchange between Euros and Serbina Dinar
    introcs.assert_equals(
    '{ "src":"30 Euros", "dst":"3512.2657203061 Serbian Dinar", "valid":true, "err":"" }',
    a1.currency_response('EUR', 'RSD', 30.0))

    #Tests JSON response to exchange between Romanian Lei and Euros
    introcs.assert_equals(
    '{ "src":"30 Romanian Lei", "dst":"6.0317070995362 Euros", "valid":true, "err":"" }',
    a1.currency_response('RON', 'EUR', 30.0))

    #Tests JSON response to exchange between Polish Zloty and Euros
    introcs.assert_equals(
    '{ "src":"30 Polish Zloty", "dst":"6.9990556152085 Euros", "valid":true, "err":"" }',
    a1.currency_response('PLN', 'EUR', 30.0))

    #Tests JSON response to invalid src
    introcs.assert_equals(
    '{ "src":"", "dst":"", "valid":false, "err":"Source currency code is invalid." }',
    a1.currency_response('ALPHA', 'EUR', 30.0))

    #Tests JSON response to invalid dst
    introcs.assert_equals(
    '{ "src":"", "dst":"", "valid":false, "err":"Exchange currency code is invalid." }',
    a1.currency_response('PLN', 'ALPHA', 30.0))

    #Tests JSON response to invalid src and dst
    introcs.assert_equals(
    '{ "src":"", "dst":"", "valid":false, "err":"Source currency code is invalid." }',
    a1.currency_response('ALPHA', 'ALPHA', 30.0))

    print("All C tests have passed! Yay!")


def testD():
    """
    Test procedure for Part D
    """

    #Tests if USD (a valid code) is a valid currency code
    introcs.assert_equals(True, a1.is_currency('USD'))

    #Tests if SIGMA (an invalid code) is an invalid currencey code
    introcs.assert_equals(False, a1.is_currency('SIGMA'))

    #Tests if 64.375 is the exchange rate for 2.5 United States Dollars to Cuban Pesos
    introcs.assert_equals(64.375, a1.exchange('USD', 'CUP', 2.5))

    #Tests if 7.496255 is the exchange rate for 2.5 United States Dollars to Cuban Pesos
    introcs.assert_equals(3.0071682460108, a1.exchange('AUD', 'EUR', 5.0))

    print("All D tests have passed! Yay!")


# SCRIPT CODE
testA()
testB()
testC()
testD()
print('Module a1 passed all tests.')
