import requests
import pandas as pd
import demjson3  # handles JavaScript-like JSON

# URL for the Warframe Riven data
url = "https://www-static.warframe.com/repos/weeklyRivensPC.json"

# Fetch raw text
response = requests.get(url)
raw_text = response.text

# Parse using demjson3 (handles unquoted keys and single quotes)
data = demjson3.decode(raw_text)

# Convert JSON data to DataFrame
df = pd.DataFrame(data)

# Ask user for a mod/weapon name to search
search_term = input("Enter weapon/mod name to search (leave blank to skip): ").strip()

if search_term:
    # Case-insensitive search on 'compatibility'
    results = df[df['compatibility'].str.contains(search_term, case=False, na=False)]
    if results.empty:
        print(f"No matches found for '{search_term}'")
    else:
        print(results)
else:
    print("No search term provided, exporting full dataset.")

# Save DataFrame to Excel
file_path = "weekly_rivens.xlsx"
df.to_excel(file_path, index=False)

print(f"\nExcel file saved as {file_path}")
