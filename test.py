from urllib.parse import urlparse, parse_qs

url="https://www.youtube.com/watch?v=VIDEO_ID&v=2"
query = urlparse(url)
parse = parse_qs(query.query)['v'][0]
print(parse)