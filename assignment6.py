import os
import requests
from urllib.parse import urlparse

def main():
    #Prompt user for URL
    url = input("Enter the URL of the image: ").strip()
    
    #Create directory for images
    os.makedirs("Fetched_Images", exist_ok=True)
    
    try:
        #Download the image
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  #Raise exception for HTTP errors
        
        #Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        #Generate filename if none found in URL
        if not filename:
            filename = f"downloaded_image.{response.headers.get('content-type', '').split('/')[-1]}"
        else:
            #Add extension if missing (based on content-type)
            if '.' not in filename:
                ext = response.headers.get('content-type', '').split('/')[-1]
                filename = f"{filename}.{ext}" if ext else f"{filename}.jpg"
        
        #Save the image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Image successfully saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "_main_":
    main()