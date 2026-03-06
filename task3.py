from task1 import scrape_top_list
from pprint import pprint


def group_by_decade(movies):
    years = []
    decade_list = {}
    for movie in movies:
        years.append(movie['year'])
    chota = min(years)
    bada = max(years)
    chota = chota - (chota%10)
    decades = list(range(chota, bada, 10))
    for d in decades:
        for movie in movies:
            year = movie['year']
            if year>d and year<d+10:
                if d in decade_list:
                    decade_list[d].append(movie)
                else:
                    decade_list[d] = [movie]
    pprint(decade_list)

movies = scrape_top_list()
group_by_decade(movies)