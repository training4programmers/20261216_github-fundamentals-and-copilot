# Citation style examples

Each example gives a case (title, citation, the court's citation abbreviation, year decided), a request, and the exact result.

## Example 1: full, no pin, supreme court (the reporter names the court, so the parenthetical holds only the year)

- Case: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77, court abbreviation Wm., decided 2020
- Request: style=full
- Result: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77 (2020)

## Example 2: full, with a pin

- Case: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77, court abbreviation Wm., decided 2020
- Request: style=full, pin=80
- Result: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77, 80 (2020)

## Example 3: full, court of appeals (the parenthetical holds the court abbreviation and the year)

- Case: Harlow v. Brandt Logistics Co., 41 Wm. App. 3d 212, court abbreviation Wm. Ct. App., decided 2023
- Request: style=full, pin=215
- Result: Harlow v. Brandt Logistics Co., 41 Wm. App. 3d 212, 215 (Wm. Ct. App. 2023)

## Example 4: full, Calder supreme court

- Case: Brennock v. Salt Marsh Cooperative, 97 Cald. 15, court abbreviation Cald., decided 2025
- Request: style=full, pin=18
- Result: Brennock v. Salt Marsh Cooperative, 97 Cald. 15, 18 (2025)

## Example 5: short

- Case: Okafor v. Westmark Department of Labor, 195 Wm. 301, court abbreviation Wm., decided 2022
- Request: style=short, pin=305
- Result: Okafor, 195 Wm. at 305

## Example 6: short, court of appeals

- Case: Fenwick Orchards v. Lathom County, 52 Wm. App. 3d 8, court abbreviation Wm. Ct. App., decided 2025
- Request: style=short, pin=11
- Result: Fenwick Orchards, 52 Wm. App. 3d at 11

## Example 7: a short citation without a pin is rejected

- Case: Okafor v. Westmark Department of Labor, 195 Wm. 301, court abbreviation Wm., decided 2022
- Request: style=short
- Result: status 422, code pinpoint_required

## Example 8: a pin before the case's first page is rejected

- Case: Okafor v. Westmark Department of Labor, 195 Wm. 301, court abbreviation Wm., decided 2022
- Request: style=full, pin=300
- Result: status 422, code pinpoint_before_first_page
