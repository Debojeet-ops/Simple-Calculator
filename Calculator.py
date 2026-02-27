

import os
import re
import sys


def add(a, b):
	return a + b


def subtract(a, b):
	return a - b


def multiply(a, b):
	return a * b


def divide(a, b):
	if b == 0:
		raise ZeroDivisionError("Cannot divide by zero")
	return a / b


def calculate(a, operator, b):
	ops = {
		'+': add,
		'-': subtract,
		'*': multiply,
		'x': multiply,
		'×': multiply,
		'/': divide,
		'÷': divide,
	}
	func = ops.get(operator)
	if func is None:
		raise ValueError(f"Unsupported operator: {operator}")
	return func(a, b)


def parse_expression(expr):
	expr = expr.strip()
	expr = expr.replace('×', '*').replace('÷', '/')
	pattern = r'^([+-]?\d+(?:\.\d+)?)\s*([+\-*/])\s*([+-]?\d+(?:\.\d+)?)$'
	m = re.match(pattern, expr)
	if not m:
		raise ValueError("Invalid expression. Use format: number operator number")
	a = float(m.group(1))
	op = m.group(2)
	b = float(m.group(3))
	return a, op, b


def clear_screen():
	if os.name == 'nt':
		os.system('cls')
	else:
		os.system('clear')


def main():
	last_result = None
	while True:
		print('\nSimple Calculator')
		print('1) Calculate expression (e.g. 2 + 2)')
		print('2) Clear screen')
		print('3) Exit')
		choice = input('Choose an option [1-3]: ').strip()
		if choice == '1':
			expr = input('Enter expression (or type "clear" to clear screen): ').strip()
			if expr.lower() == 'clear':
				clear_screen()
				last_result = None
				continue
			try:
				a, op, b = parse_expression(expr)
				try:
					result = calculate(a, op, b)
				except ZeroDivisionError as zde:
					print(f'Error: {zde}')
					continue
				last_result = result
				if result.is_integer():
					print(f'Result: {int(result)}')
				else:
					print(f'Result: {result}')
			except ValueError as ve:
				print(f'Input error: {ve}')
				continue
		elif choice == '2':
			clear_screen()
			last_result = None
			print('Cleared.')
		elif choice == '3':
			print('Goodbye.')
			break
		else:
			print('Invalid choice. Enter 1, 2 or 3.')


if __name__ == '__main__':
	try:
		main()
	except (KeyboardInterrupt, EOFError):
		print('\nExiting.')
		sys.exit(0)

