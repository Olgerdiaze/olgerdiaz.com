"""Sincroniza casos.json con la playlist pública "Casos de Éxito" de YouTube.
- Video nuevo en la playlist: se agrega al inicio, sin frase (la tarjeta muestra "Nuevo caso de éxito").
- Video que ya no está en la playlist: se quita.
- Lo demás (nombre, frase, detalle) no se toca.
"""
import json, re, sys, urllib.request

PLAYLIST = "PLYnSANG0wR_6v2nYlfTd3ZZ0WO03jrO7t"
URL = f"https://www.youtube.com/feeds/videos.xml?playlist_id={PLAYLIST}"

xml = urllib.request.urlopen(URL, timeout=30).read().decode("utf-8")
ids = re.findall(r"<yt:videoId>([^<]+)</yt:videoId>", xml)
titles = re.findall(r"<entry>.*?<title>([^<]*)</title>", xml, flags=re.S)
if not ids:
    sys.exit("La playlist vino vacía; no se cambia nada.")

with open("casos.json", encoding="utf-8") as f:
    casos = json.load(f)

known = {c["id"] for c in casos}
nuevos = [{"id": i, "nombre": "", "detalle": "", "tipo": "nuevo", "frase": "", "titulo": t}
          for i, t in zip(ids, titles) if i not in known]
quedan = [c for c in casos if c["id"] in set(ids)]
resultado = nuevos + quedan

if resultado != casos:
    with open("casos.json", "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Actualizado: {len(nuevos)} nuevos, {len(casos) - len(quedan)} quitados.")
else:
    print("Sin cambios.")
