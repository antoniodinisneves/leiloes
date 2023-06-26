def div_class_info(div_name):
    divs = soup.find_all('div', class_=div_name)
    a_tag = div.find('a')