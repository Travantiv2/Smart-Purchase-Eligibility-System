# Smart Purchase Eligibility System

A beginner Python project that determines customer discount eligibility based on age, membership status, and purchase amount.

## Overview

The Smart Purchase Eligibility System simulates a basic online store checkout process. It collects customer information and uses conditional logic to determine whether the customer qualifies for a discount.

The program calculates the applicable discount and displays the customer's final purchase amount.

## Features

- Collects customer information through user input.
- Determines discount eligibility based on age.
- Checks store membership status.
- Applies discounts based on purchase amount.
- Calculates the final purchase total.
- Displays a transaction summary.

## Business Rules

| Condition | Discount |
|---|---|
| Customer is under 13 | Not eligible |
| Customer is 13 or older and a member | 15% |
| Customer is 13 or older and not a member | 5% |
| Purchase below $25 | No discount |

Purchases below $25 do not qualify for discounts, regardless of membership status.

## Technologies Used

- Python 3

## Concepts Practiced

- Conditional statements (`if`, `elif`, `else`)
- Boolean logic
- Comparison operators
- Variables and data types
- User input
- Basic arithmetic
- F-string formatting

## Project Status

**In Progress**

This project is part of my ongoing Python learning journey, focused on strengthening conditional logic and developing practical programming skills.

## Future Improvements

- Implement input validation.
- Handle invalid customer information.
- Improve transaction summaries.
- Expand discount eligibility rules.

## Author

**Travanti**

GitHub: [@Travantiv2](https://github.com/Travantiv2)