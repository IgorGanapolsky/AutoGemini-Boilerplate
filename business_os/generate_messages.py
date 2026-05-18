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
{opener} 

I'm helping devs land the $150k-$300k Automotive roles (GM/Rivian/Parsons). I built a Kotlin boilerplate that handles the Android Auto host validation + Gemini AI integration so you can add a high-end AI project to your portfolio today.

Skip the documentation and land the contract: 
https://iganapolsky.gumroad.com/l/automotive-ai-masterclass

Let me know if you have any technical questions!
"""
                    print(message)
    except FileNotFoundError:
        print(f"Error: {leads_file} not found.")

if __name__ == "__main__":
    generate_outreach('business_os/leads.csv')
