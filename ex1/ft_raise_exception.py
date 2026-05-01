# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_raise_exception.py                              :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kmurched <kmurched@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/04/27 13:32:00 by kmurched          #+#    #+#              #
#    Updated: 2026/04/29 12:48:14 by kmurched         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

"""
Invalid number handling.
What happens if the temperature is too cold or too warm?
"""

import sys
sys.path.insert(0, '/home/kmurched/Desktop/Modules.py/Module02')
from ex0.ft_first_exception import input_temperature, test_temperature, format_temp

def hot_cold_check(temp_str):
	try:
		results = int(temp_str)
		if results < 0: 
			raise ValueError (f"{results}°C is too cold for plants (min 0°C)")
		if results > 40:
			raise ValueError (f"{results} is too hot for plants (max 40°C)")
		return results
	except ValueError as e:
		print(f"Caught input_temperature error: {e}")

def run_test(value):
	print(f"Input data is '{value}'")
	result = hot_cold_check(value)
	if result is not None:
		print(format_temp(result))
	print()

def main():
	print("=== Garden Temperature ===\n")
	run_test("25")	
	run_test("abc")
	run_test("100")
	run_test("-50")
if __name__ == "__main__":
	main()
	print("All tests completed - program didn't crash!")