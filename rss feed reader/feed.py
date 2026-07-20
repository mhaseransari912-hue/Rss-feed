import feedparser
d = feedparser.parse(input("please enter your link"))
print("Title:",d.feed.get("title","error"))
print("Link:",d.feed.get("link","no link found"))
print("description:",d.feed.get("description","no description found"))

for entry in d.entries[:10]:
    print("article title:", entry.title)
    print("article link:",entry.link)
    print("article summary:",entry.get('summary','N/A'))
    print("-" * 30)


