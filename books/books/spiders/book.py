import scrapy
from books.items import BooksItem

class BookSpider(scrapy.Spider):
    name = "book"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        for book in response.css("article.product_pod"):
            item = BooksItem()
            item["url"] = book.css("h3>a::attr(href)").get()
            item["title"] = book.css("h3>a::attr(title)").get()
            item["price"] = book.css(".price_color::text").get()
            item["img"] = book.css(".image_container>a>img::attr(src)").get()
            yield item
        #pagination
            next_page = response.css("li.next>a::attr(href)").get() #get link
            if next_page:  
                next_page_url = response.urljoin(next_page) #combining with base url bec it shows page-2.html and actually url is https://books.toscrape.com/page-2.html
                yield scrapy.Request(url = next_page_url,callback = self.parse)