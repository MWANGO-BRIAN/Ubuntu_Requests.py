Python 
import os
import requests
from urllib.parse import urlparse
import sys

def fetch_image():
    url = input("Please enter the URL of the image to download: ").strip()
    
    # Create directory if it doesn't exist
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)
    
    # Extract filename from URL or generate one if not available
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    
    filepath = os.path.join(directory, filename)
    
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Check for HTTP errors
        
        # Save image in binary mode
        with open(filepath, 'wb') as file:
            for chunk in response.iter_content(1024):
                file.write(chunk) 
        
        print(f"Image downloaded and saved as '{filepath}'")
        
    except requests.exceptions.RequestException as e:
        print(f"Failed to download image. Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    fetch_image() 
# Example usage:
# Run the script and input a valid image URL when prompted.
# The image will be saved in the 'Fetched_Images' directory.
