import os
import requests
from bs4 import BeautifulSoup

base_url = "https://www.matematica.pt/en/useful/kangaroo-questions.php"
output_dir = "kangaroo_pdfs"

os.makedirs(output_dir, exist_ok=True)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

print("Connecting to matematica.pt...")
try:
    response = requests.get(base_url, headers=headers)
    response.raise_for_status()
except Exception as e:
    print(f"Failed to connect: {e}")
    exit()

soup = BeautifulSoup(response.text, 'html.parser')
links = soup.find_all('a', href=True)
pdf_count = 0

print("Scanning and downloading Kangaroo Math papers...")
for link in links:
    href = link['href']

    if '.pdf' in href.lower():
        # Strip out any pre-existing language markers or leading slashes to normalize the path
        clean_href = href.lstrip('/')
        if clean_href.startswith('en/useful/'):
            clean_href = clean_href.replace('en/useful/', '')
        elif clean_href.startswith('useful/'):
            clean_href = clean_href.replace('useful/', '')

        # FIX: Construct the exact absolute URL that the server expects
        full_url = f"https://www.matematica.pt/en/{clean_href}"

        # Isolate the clean file name
        file_name = clean_href.split('/')[-1].split('?')[0]

        if not file_name.lower().endswith('.pdf'):
            continue

        target_path = os.path.join(output_dir, file_name)

        print(f"Downloading: {file_name}")
        try:
            with requests.get(full_url, headers=headers, stream=True) as r:
                r.raise_for_status()
                with open(target_path, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        f.write(chunk)
            pdf_count += 1
            print(" -> Saved successfully!")
        except Exception as e:
            print(f" -> Failed to download from {full_url}: {e}")

print(
    f"\nSuccess! Total downloaded files: {pdf_count}. Check the '{output_dir}' folder!")

# import os
# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urlparse

# base_url = "https://www.matematica.pt/en/useful/kangaroo-questions.php"
# output_dir = "kangaroo_pdfs"

# os.makedirs(output_dir, exist_ok=True)

# # Web servers sometimes block scripts that don't have a "User-Agent" header
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
# }

# print("Connecting to matematica.pt...")
# try:
#     response = requests.get(base_url, headers=headers)
#     response.raise_for_status()
# except Exception as e:
#     print(f"Failed to connect: {e}")
#     exit()

# soup = BeautifulSoup(response.text, 'html.parser')
# links = soup.find_all('a', href=True)
# pdf_count = 0

# print("Scanning and downloading Kangaroo Math papers...")
# for link in links:
#     href = link['href']

#     # We only care about links pointing to PDF files
#     if '.pdf' in href.lower():

#         # FIX: Force the link to build from the site root if it doesn't have it
#         if href.startswith('http'):
#             full_url = href
#         elif href.startswith('/'):
#             full_url = "https://www.matematica.pt" + href
#         else:
#             # If it's a completely loose relative path like 'docs/kangaroo/...'
#             full_url = "https://www.matematica.pt/" + href

#         # Clean any trailing query tags (e.g., ?id=2) from the URL string
#         clean_path = urlparse(full_url).path
#         file_name = os.path.basename(clean_path)

#         if not file_name.lower().endswith('.pdf'):
#             continue

#         target_path = os.path.join(output_dir, file_name)

#         print(f"Downloading: {file_name}")
#         try:
#             with requests.get(full_url, headers=headers, stream=True) as r:
#                 # If the root fallback fails, try a subfolder fallback before skipping
#                 if r.status_code == 404 and not href.startswith('/'):
#                     alt_url = "https://www.matematica.pt/en/useful/" + href
#                     r = requests.get(alt_url, headers=headers, stream=True)

#                 r.raise_for_status()
#                 with open(target_path, 'wb') as f:
#                     for chunk in r.iter_content(chunk_size=8192):
#                         f.write(chunk)
#             pdf_count += 1
#             print(" -> Saved!")
#         except Exception as e:
#             print(f" -> Failed to download: {e}")

# print(
#     f"\nFinished! Downloaded {pdf_count} files into the '{output_dir}' directory.")

# import os
# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urlparse

# base_url = "https://www.matematica.pt/en/useful/kangaroo-questions.php"
# output_dir = "kangaroo_pdfs"

# os.makedirs(output_dir, exist_ok=True)

# # Web servers sometimes block scripts that don't have a "User-Agent" header
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
# }

# print("Connecting to matematica.pt...")
# try:
#     response = requests.get(base_url, headers=headers)
#     response.raise_for_status()
# except Exception as e:
#     print(f"Failed to connect: {e}")
#     exit()

# soup = BeautifulSoup(response.text, 'html.parser')
# links = soup.find_all('a', href=True)
# pdf_count = 0

# print("Scanning and downloading Kangaroo Math papers...")
# for link in links:
#     href = link['href']

#     # We only care about links pointing to PDF files
#     if '.pdf' in href.lower():

#         # FIX: Force the link to build from the site root if it doesn't have it
#         if href.startswith('http'):
#             full_url = href
#         elif href.startswith('/'):
#             full_url = "https://www.matematica.pt" + href
#         else:
#             # If it's a completely loose relative path like 'docs/kangaroo/...'
#             full_url = "https://www.matematica.pt/" + href

#         # Clean any trailing query tags (e.g., ?id=2) from the URL string
#         clean_path = urlparse(full_url).path
#         file_name = os.path.basename(clean_path)

#         if not file_name.lower().endswith('.pdf'):
#             continue

#         target_path = os.path.join(output_dir, file_name)

#         print(f"Downloading: {file_name}")
#         try:
#             with requests.get(full_url, headers=headers, stream=True) as r:
#                 # If the root fallback fails, try a subfolder fallback before skipping
#                 if r.status_code == 404 and not href.startswith('/'):
#                     alt_url = "https://www.matematica.pt/en/useful/" + href
#                     r = requests.get(alt_url, headers=headers, stream=True)

#                 r.raise_for_status()
#                 with open(target_path, 'wb') as f:
#                     for chunk in r.iter_content(chunk_size=8192):
#                         f.write(chunk)
#             pdf_count += 1
#             print(" -> Saved!")
#         except Exception as e:
#             print(f" -> Failed to download: {e}")

# print(f"\nFinished! Downloaded {pdf_count} files into the '{output_dir}' directory.")

# import os
# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urljoin, urlparse

# # Target URL and target download directory
# base_url = "https://www.matematica.pt/en/useful/kangaroo-questions.php"
# output_dir = "kangaroo_pdfs"

# # Create the folder on your computer if it doesn't exist
# os.makedirs(output_dir, exist_ok=True)

# print("Connecting to matematica.pt...")
# try:
#     headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
#     response = requests.get(base_url, headers=headers)
#     response.raise_for_status()
# except Exception as e:
#     print(f"Failed to connect to the website: {e}")
#     exit()

# soup = BeautifulSoup(response.text, 'html.parser')

# # Find all links on the page
# links = soup.find_all('a', href=True)
# pdf_count = 0

# print("Scanning for PDF files...")
# for link in links:
#     href = link['href']

#     # Check if the link targets a PDF file
#     if '.pdf' in href.lower():
#         # Handle structural anomalies by building a proper absolute URL
#         if href.startswith('/'):
#             full_url = "https://www.matematica.pt" + href
#         else:
#             full_url = urljoin(base_url, href)

#         # Clean up any URL query parameters (e.g., ?id=2) to get the clean file name
#         clean_path = urlparse(full_url).path
#         file_name = os.path.basename(clean_path)

#         # Safe fallback if the filename parsing fails
#         if not file_name or not file_name.lower().endswith('.pdf'):
#             file_name = f"kangaroo_document_{pdf_count}.pdf"

#         target_path = os.path.join(output_dir, file_name)

#         print(f"Downloading: {file_name}")
#         try:
#             with requests.get(full_url, headers=headers, stream=True) as r:
#                 r.raise_for_status()
#                 with open(target_path, 'wb') as f:
#                     for chunk in r.iter_content(chunk_size=8192):
#                         f.write(chunk)
#             pdf_count += 1
#             print(f" Saved successfully.")
#         except Exception as e:
#             print(f"  Skipping file. Download failed for {full_url}: {e}")

# print(f"\nTask complete! Processed and saved {pdf_count} PDFs inside the '{output_dir}' folder.")
