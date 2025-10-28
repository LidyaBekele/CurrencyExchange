"""
User interface for module currency

When run as a script, this module prompts the user for two currencies and
an amount. It prints out the result of converting the first currency to
the second.

Author: Lidya Bekele (lyb4) and Riya Gupta (rg823)
Date:   09/20/24
"""
import a1


source = input("Enter source currency: ").upper()
target = input("Enter target currency: ").upper()
amount = float(input("Enter original amount: ").upper())

print("You can exchange " + str(amount) + " " + source + " for " +
    str(float(a1.exchange(source,target,amount))) + " " + target + ".")
