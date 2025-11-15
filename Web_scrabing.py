import csv
import requests
from bs4 import BeautifulSoup

url = 'https://www.imdb.com/chart/moviemeter/'
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

movie_containers = soup.find_all('td',class_='titlecolumn')

#membuat file csv dan write the headers
with open('movie_data.csv', 'w',newline='', encoding='utf-8') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(['Title','Year','Rating'])
    
    
    for container in movie_containers:
        title = container.a.text
        year = container.span.text
        
        rating_container = container.find_next('td',class_='ratingcolumn imbd rating')
        rating = rating_container.strong.text if rating_container.strong else 'N/A'
        
        writer.writerow([title,year,rating])
        
print("Data extracted")
