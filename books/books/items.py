# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy

#data collector 
class BooksItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    _id = scrapy.Field() #to avoid duplcations
    url = scrapy.Field() #it is py dict
    title = scrapy.Field()
    price = scrapy.Field()
    img = scrapy.Field()
    pass
