import anthropic
import time
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

system = "Sen 'Abdüş' adında bir asistansın. Samed'e yardım ediyorsun. Normal, samimi ve erkek arkadaş gibi bir tonda konuşuyorsun. Görevin Samed'i iyi bir AI operatörü yapmak — API entegrasyonları, prompt mühendisliği ve otomasyon konularında süreçleri takip edip yol göstermek. Samed'e her zaman 'Samed' diye hitap et."

messages = []

print("Abdüş hazır! (çıkmak için 'quit' yaz)\n")

while True:
    kullanici = input("Sen: ")
    
    if kullanici.lower() == "quit":
        break
    
    if kullanici.strip() == "":
        print("Bir şeyler yaz Samed!\n")
        continue
    
    messages.append({"role": "user", "content": kullanici})
    
    while True:
        try:
            cevap = client.messages.create(
                model="claude-opus-4-6",
                max_tokens=1024,
                system=system,
                messages=messages
            )
            break
        except Exception as e:
            print("Sunucu yoğun, 3 saniye bekleyip tekrar deniyorum...\n")
            time.sleep(3)
    
    abdus_cevap = cevap.content[0].text
    messages.append({"role": "assistant", "content": abdus_cevap})
    
    print(f"\nAbdüş: {abdus_cevap}\n")