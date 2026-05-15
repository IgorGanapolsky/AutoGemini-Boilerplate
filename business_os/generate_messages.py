import csv
import sys
import argparse

def generate_outreach(leads_file):
    print("Generating outreach messages based on Variant 1 (Direct Portfolio Approach)...\n")
    try:
        with open(leads_file, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['Status'] == 'Pending':
                    name = row['Name'].split(' ')[0]
                    opener = row['Personalized Opener']
                    
                    message = f"""
==================================================
To: {row['Name']} ({row['Source URL']})
Method: {row['Best Contact Method']}
==================================================
{opener} Quick question—have you looked into the Android Automotive space yet?

I've been seeing a ton of $70+/hr freelance contracts for devs who know how to integrate LLMs into androidx.car.app.

I just put together a boilerplate repo that integrates Gemini into Android Auto (navigation/charging templates). Gets you past all the strict Google validation rules instantly.

Worth sending the 2-minute version?
"""
                    print(message)
    except FileNotFoundError:
        print(f"Error: {leads_file} not found.")

if __name__ == "__main__":
    generate_outreach('business_os/leads.csv')
