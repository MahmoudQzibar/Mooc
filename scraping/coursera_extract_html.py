import requests as re

urls = [
    'https://www.coursera.org/learn/foundations-data/reviews?star=5&page=1',]
file_name = 'reviews.html'

with open(file_name, 'a', encoding='utf-8') as file:
    for url in urls:
        try:
            response = re.get(url)
            response.raise_for_status()
        
        except re.exceptions.HTTPError as err:
            print(f"HTTP error occurred: {err} for URL: {url}")
        except Exception as err:
            print(f"An error occurred: {err} for URL: {url}")

        else:
            html = response.text
            file.write(html)
            print(f"HTML content for URL {url} has been saved to {file_name}")