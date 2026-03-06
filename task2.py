from task1 import scrape_top_list
from pprint import pprint

def group_by_year():
    movies = scrape_top_list()
    movie_by_year = {}
    for i in movies:
        year = i['year']
        if year in movie_by_year :
            movie_by_year[year].append(i)
        else:
            movie_by_year[year] = [i]
    return movie_by_year
years = group_by_year ()
pprint(years)
