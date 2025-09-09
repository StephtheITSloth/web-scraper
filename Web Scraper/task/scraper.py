import requests
from bs4 import BeautifulSoup

def main():
    url = input("Input the URL:\n")
    headers = {'Accept-Language': 'en-US,en;q=0.5'}
    if "/articles/" not in url:
        print("Invalid page!")
    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            title = soup.find('title')
            if title == None:
                raise requests.exceptions.RequestException
                print('Invalid page!')
            description = soup.find('meta', attrs={'name': 'description'})

            if description == None:
                raise Exception

            print({"title": title.text, "description": description.get("content")})
    except requests.exceptions.RequestException:
        print("Invalid page!")
    except Exception:
        print("Invalid page!")

if __name__ == "__main__":
    main()