import requests
from http import HTTPStatus
from bs4 import BeautifulSoup

def main():
    url = input()
    response = requests.get(url)
    if HTTPStatus.OK == response.status_code:
        with open("source.html", 'wb') as file:

            file.write(response.content)
            print("Content saved.")
    else:
        print(f'The URL returned {response.status_code}!')


if __name__ == "__main__":
    main()