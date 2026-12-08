# İlan ver reel'inin story sürümü: 1080x1920 JPEG. İçerik y<=1650'de biter; alt ~270 px link çıkartması bölgesi için boş bırakılır.
# Kullanım: OUT=../2026-12-08 python3 story_ilan.py
import asyncio, os
from playwright.async_api import async_playwright
from PIL import Image
import film
OUT=os.environ.get('OUT','../2026-12-08'); os.makedirs(OUT,exist_ok=True)
N=7
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for i in range(N):
            await pg.set_content(film.html_ilan(i,N,{},story=True)); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/tmp/story_ilan_{i+1}.png')
        await b.close()
    for i in range(N):
        Image.open(f'/tmp/story_ilan_{i+1}.png').convert('RGB').save(f'{OUT}/story_ilan_{i+1}.jpg',quality=93)
asyncio.run(main())
