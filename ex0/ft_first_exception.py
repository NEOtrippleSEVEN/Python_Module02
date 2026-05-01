# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_first_exception.py                              :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kmurched <kmurched@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/04/27 12:58:30 by kmurched          #+#    #+#              #
#    Updated: 2026/04/29 12:48:05 by kmurched         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

"""
How do you handle corrupt or invalid data?
Create a Data validation layer.. simple?
"""

def input_temperature(temp_str):
	return(int(temp_str))
def test_temperature(temp_str:str):
	try:
		result = input_temperature(temp_str)
		return result
	except ValueError:
		print(f"Caught input_temperature error: invalid literal for int() with base 10: '{temp_str}'\n")
def format_temp(temp_str):
	return f"Temperature is now {temp_str}°C"

def main():
	print("=== Garden Temperature ===\n")
	test_temperature("25")
	printable = format_temp("25")
	print(printable)
	print(f"Input data is 'abc'")
	string = test_temperature('abc')
	if string is not None:
		print(format_temp(string))

if __name__ == "__main__":
	main()
	print("\nAll tests completed - program didn't crash!")