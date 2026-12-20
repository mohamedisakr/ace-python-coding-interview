import os
import urllib.parse
import requests
from bs4 import BeautifulSoup

# The URL you provided
URL = "https://cemc.uwaterloo.ca/resources/past-contests?grade=All&academic_year=All&contest_category=13&view_query=block_config_key%3Dpast_contest%3A1srMgUG8ZWnN5_Mx6CmP5HeP-aleHwL0jgxyVUuVYE4&block_config_key=past_contest%3A1srMgUG8ZWnN5_Mx6CmP5HeP-aleHwL0jgxyVUuVYE4&page=0"

# Folder where PDFs will be saved
DOWNLOAD_FOLDER = "cemc_pdfs"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

# Headers to mimic a browser request (prevents the site from blocking the script)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

print("Fetching the webpage...")
response = requests.get(URL, headers=HEADERS)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Find all anchor tags with href attributes
    links = soup.find_all("a", href=True)
    pdf_count = 0

    print("Scanning for PDF links...")
    for link in links:
        href = link["href"]
        
        # Check if the link points to a PDF file
        if href.lower().endswith(".pdf"):
            # Construct the absolute URL if it's a relative link
            pdf_url = urllib.parse.urljoin(URL, href)
            
            # Get the filename from the URL
            filename = os.path.basename(urllib.parse.urlsplit(pdf_url).path)
            if not filename:
                filename = f"contest_file_{pdf_count}.pdf"
                
            file_path = os.path.join(DOWNLOAD_FOLDER, filename)
            
            print(f"Downloading: {filename}...")
            try:
                pdf_response = requests.get(pdf_url, headers=HEADERS, stream=True)
                if pdf_response.status_code == 200:
                    with open(file_path, "wb") as f:
                        for chunk in pdf_response.iter_content(chunk_size=8192):
                            f.write(chunk)
                    pdf_count += 1
                else:
                    print(f"Failed to download {filename} (Status code: {pdf_response.status_code})")
            except Exception as e:
                print(f"Error downloading {filename}: {e}")

    print(f"\nSuccess! Downloaded {pdf_count} PDF files to the '{DOWNLOAD_FOLDER}' directory.")
else:
    print(f"Failed to retrieve the webpage. Status code: {response.status_code}")
