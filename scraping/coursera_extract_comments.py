import re

with open('reviews.html', 'r', encoding='utf-8') as file:
    html_text = file.read()

html_text_cleaned = re.sub(r'\s+', ' ', html_text)

reviewer_name_pattern = r'<p class="cds-119 reviewerName p-x-1s css-dmxkm1 cds-121"><span>(.*?)</span></p>'
date_of_review_pattern = r'<p class="cds-119 dateOfReview p-x-1s css-dmxkm1 cds-121">(.*?)</p>'
content_pattern = r'<p><span><span>(.*?)</span></span></p>'

reviewer_names = re.findall(reviewer_name_pattern, html_text_cleaned, re.DOTALL)
date_of_reviews = re.findall(date_of_review_pattern, html_text_cleaned, re.DOTALL)
contents = re.findall(content_pattern, html_text_cleaned, re.DOTALL)

with open('results.txt', 'a', encoding='utf-8') as output_file:
    for reviewer_name, date_of_review, content in zip(reviewer_names, date_of_reviews, contents):
        output_file.write(f'"{reviewer_name.strip()}",')
        output_file.write(f'"{date_of_review.strip()}",')
        output_file.write(f'"{content.strip()}",')
        output_file.write('"5"')
        output_file.write('\n')  
