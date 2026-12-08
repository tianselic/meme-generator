# Meme Generator

Avtor: Tian Selič

Spletna aplikacija, ki omogoča nalaganje slike, vnos zgornjega in spodnjega teksta in generiranje mema, ki se prikaže v brskalniku.

Uporabljeno: Python, Flask, Pillow, Docker.

## Zagon z Dockerjem

```
docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
```

Aplikacija je nato dostopna na http://localhost:5000.
