import requests

import os

def fetch_image():
    
    url = input("Enter the image URL: ")
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url  

    #create a directory to save the image if it doesn't exist
    
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:

        #Download the image
        response = requests.get(url, stream=True)
        response.raise_for_status() #Check for errors

        #Extract the filename
        filename = os.path.basename(url)
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join(folder, filename)

        #Save Image
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"Image successfully fetched and saved as {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the image: {e}")
        
fetch_image()

