import json
from urllib.request import urlopen

with urlopen("https://www.askcrawl.com/samples/all.json", timeout=30) as response:
    engines = json.load(response)["engines"]
for engine in ["doubao.app", "yuanbao.app", "qwen.app"]:
    answer = engines[engine]["basic"]
    cards = answer.get("products")
    print(engine, answer["evidence"]["captured_at"], answer["prompt"],
          len(cards) if cards is not None else "未知")
    for card in cards or []:
        print(card["position"], card.get("title"), card.get("platform"),
              card.get("price_text"), card.get("price"), card.get("currency"))
