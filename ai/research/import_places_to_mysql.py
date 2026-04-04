import json
import re
import pymysql

DB_CONFIG = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "MIWa",
    "port": 3306,
    "cursorclass": pymysql.cursors.DictCursor,
}

PLACES_JSON_PATH = "places.json"


def load_all_places(path: str):
    """Charge tous les blocs JSON concaténés dans places.json et fusionne les tableaux `places`.

    Le fichier peut contenir plusieurs objets racine { ... } à la suite.
    On les lit un par un avec JSONDecoder.raw_decode, puis on fusionne.
    """
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    decoder = json.JSONDecoder()
    idx = 0
    docs = []

    while idx < len(content):
        # Sauter les espaces entre les objets
        while idx < len(content) and content[idx].isspace():
            idx += 1
        if idx >= len(content):
            break

        obj, pos = decoder.raw_decode(content, idx)
        docs.append(obj)
        idx = pos

    all_places = []
    for doc in docs:
        all_places.extend(doc.get("places", []))

    # Dédoublonner par id
    unique = []
    seen_ids = set()
    for p in all_places:
        pid = p.get("id")
        if not pid or pid in seen_ids:
            continue
        seen_ids.add(pid)
        unique.append(p)

    return unique


def slugify(value: str) -> str:
    """Crée un slug simple à partir du nom.

    Exemple : "Fondation Zinsou" -> "fondation-zinsou".
    """
    value = value.lower().strip()
    # Remplacer tout ce qui n'est pas lettre ou chiffre par des tirets
    value = re.sub(r"[^a-z0-9]+", "-", value)
    # Supprimer les tirets en trop au début/fin
    value = value.strip("-")
    return value or "place"


def main():
    # Charger les données depuis places.json (plusieurs blocs possibles)
    places = load_all_places(PLACES_JSON_PATH)
    if not places:
        print("Aucun lieu trouvé dans places.json")
        return

    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cursor:
            for p in places:
                place_id = p["id"]
                name = p["name"]
                city = p.get("zone") or p.get("city", "Cotonou")
                lat = p["coords"]["lat"]
                lng = p["coords"]["lng"]
                categories = p.get("categories", [])
                price_level = p.get("price_level", 2)
                avg_duration = p.get("avg_duration", 60)
                popularity_score = p.get("popularity", 4.0)
                description = p.get("description", "")

                # Déterminer un type compatible avec l'ENUM de la table
                lower_cats = [c.lower() for c in categories]
                if "beach" in lower_cats:
                    place_type = "beach"
                elif "museum" in lower_cats:
                    place_type = "museum"
                elif "history" in lower_cats or "culture" in lower_cats:
                    place_type = "historical_site"
                elif "park" in lower_cats or "nature" in lower_cats:
                    place_type = "park"
                elif "restaurant" in lower_cats or "food" in lower_cats or "gastronomy" in lower_cats:
                    place_type = "restaurant"
                else:
                    place_type = "other"

                metadata = json.dumps(
                    {
                        "categories": categories,
                        "avg_duration": avg_duration,
                        "price_level": price_level,
                        "description": description,
                    },
                    ensure_ascii=False,
                )

                slug = slugify(name)

                sql = """
                INSERT INTO places (id, name, slug, type, city, gps_lat, gps_lng, metadata, popularity_score, is_verified)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 1)
                ON DUPLICATE KEY UPDATE
                  name = VALUES(name),
                  slug = VALUES(slug),
                  type = VALUES(type),
                  city = VALUES(city),
                  gps_lat = VALUES(gps_lat),
                  gps_lng = VALUES(gps_lng),
                  metadata = VALUES(metadata),
                  popularity_score = VALUES(popularity_score),
                  is_verified = VALUES(is_verified)
                """

                cursor.execute(
                    sql,
                    (
                        place_id,
                        name,
                        slug,
                        place_type,
                        city,
                        lat,
                        lng,
                        metadata,
                        popularity_score,
                    ),
                )

        conn.commit()
        print(f"Import terminé : {len(places)} lieux synchronisés dans la table 'places'.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
