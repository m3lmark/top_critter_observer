import requests

INAT_BASE = "https://api.inaturalist.org/v1"

def get_user_taxa(username):
    """Get all taxa observed by the user, with observation counts."""
    url = f"{INAT_BASE}/observations/species_counts"
    params = {"user_id": username, "per_page": 200}
    taxa = []
    page = 1
    while True:
        params["page"] = page
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        results = resp.json()["results"]
        if not results:
            break
        taxa.extend(results)
        page += 1
    return taxa

def get_taxon_top_observer(taxon_id):
    """Get the top observer for a given taxon."""
    url = f"{INAT_BASE}/observations/observers"
    params = {"taxon_id": taxon_id, "per_page": 1}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    observers = resp.json()["results"]
    if observers:
        return observers[0]["user"]["login"]
    return None

def find_top_taxa(username):
    taxa = get_user_taxa(username)
    top_taxa = []
    print(f"Checking {len(taxa)} taxa for user '{username}'...")
    for t in taxa:
        taxon_id = t["taxon"]["id"]
        taxon_name = t["taxon"]["name"]
        top_observer = get_taxon_top_observer(taxon_id)
        if top_observer == username:
            top_taxa.append(taxon_name)
            print(f"User '{username}' is top observer for: {taxon_name}")
    return top_taxa

if __name__ == "__main__":
    username = input("Enter iNaturalist username: ").strip()
    top_taxa = find_top_taxa(username)
    print("\nSummary:")
    if top_taxa:
        print(f"User '{username}' is top observer for {len(top_taxa)} taxa:")
        for taxon in top_taxa:
            print(f" - {taxon}")
    else:
        print(f"User '{username}' is not the top observer for any taxa.")
