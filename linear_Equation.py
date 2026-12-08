'''
Practical Assignment
Build a small house-price calculator using multiple features.

Requirements:
1. Take area as input.
2. Take number of bedrooms.
3. Take location score.
4. Apply the given equation.
5. Display predicted price.
Use this equation:
\[
Price=0.04A+6B+2L+8
\]
'''
area=int(input("Enter area: "))
bed=int(input("Enter number of bedrooms: "))
location_score=int(input("Enter location area: "))
price=0.04*area+6*bed+2*location_score+8
print(f"Price of house={price} Lakh")