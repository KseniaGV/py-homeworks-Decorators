
from datetime import  datetime
import requests
import bs4

# Декоратор из задания 2
def path_logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            start = datetime.now()
            name_func = old_function.__name__
            result = old_function(*args, **kwargs)

            with open(path, 'a', encoding='utf-8') as f:
                f.write(f'Функция {name_func} вызвалась в {start}\n')
                f.write(f'Аргументы: {args} и {kwargs}\n')
                f.write(f'Резульат: {result}\n')

            return result
        return new_function
    return __logger

# Применяем к скраперу
@path_logger('habr_articles.log')
def habr_scrap():
    KEYWORDS = ['дизайн', 'фото', 'web', 'python']

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept-Language': 'ru-RU,ru;q=0.9'
    }

    response = requests.get('https://habr.com/ru/articles/', headers=headers)
    soup = bs4.BeautifulSoup(response.text, features='lxml')

    articles_block = soup.find_all('article', class_='tm-articles-list__item')
    print(f"Найдено статей: {len(articles_block)}")
    found = 0
    for article in articles_block:
        #ищем ссылку
        link = 'https://habr.com' + article.select_one('a.tm-title__link')['href']

        #ищем название статьи
        title = article.find('a', class_ = 'tm-title__link').text.strip().lower()

        #ищем дату статьи
        time = article.select_one('time')['title']

        #ищем текст статьи
        article_text = article.find('div', class_='article-formatted-body').text.lower()
        if not article_text:
            article_text = article.find('div', class_='tm-article-body').text.lower()

        if any(keyword in article_text or keyword in title for keyword in KEYWORDS):
            found += 1
            print(f'{time} - {title} - {link}')

    result = {
        'count_articles' : len(articles_block),
        'found_articles' : found
    }
    print(f'Итог: найдено статей по ключевым словам - {found} из общего количества статей {len(articles_block)}')
    return result

if __name__ == '__main__':
    habr_scrap()