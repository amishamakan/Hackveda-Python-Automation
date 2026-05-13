import pandas as pd

business_data = [
    {
        "Company": "WebFX",
        "Service": "Digital Marketing",
        "Website": "https://www.webfx.com"
    },
    {
        "Company": "SEO Discovery",
        "Service": "SEO Services",
        "Website": "https://www.seodiscovery.com"
    },
    {
        "Company": "Social Beat",
        "Service": "Social Media Marketing",
        "Website": "https://www.socialbeat.in"
    },
    {
        "Company": "Techmagnate",
        "Service": "Content Marketing",
        "Website": "https://www.techmagnate.com"
    },
    {
        "Company": "EZ Rankings",
        "Service": "Online Marketing",
        "Website": "https://www.ezrankings.com"
    }
]

print("\nBusiness Lead Results:\n")

for i, company in enumerate(business_data, start=1):
    print(f"{i}. {company['Company']}")
    print(f"Service: {company['Service']}")
    print(f"Website: {company['Website']}\n")

df = pd.DataFrame(business_data)

df.to_csv("google_results.csv", index=False)

print("Results saved successfully in google_results.csv")