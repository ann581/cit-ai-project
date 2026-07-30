# import requests
# API_KEY = "AYvhu9Y10z9O6mVUlpcI5Xut8sthXNzjpbbEllqB"
# url=f"http://api.nasa.gov/planetary/apod?api_key={API_KEY}"
# response=requests.get(url)
# if response.status_code == 200:
#     data=response.json()
#     print("\n=====NASA Astronomy Picture of the Day=====")
#     print("Title:", data["title"])
#     print("Date:", data["date"])
#     print("Copyright:", data.get("copyright", "N/A"))
#     print("Image URL:", data["url"])
# else:
#     print("Error:", response.status_code, response.text)
#     print(response.text)
# 



import requests
ACCESS_KEY ="NBE4FUkvQE2qfaIF4UJQEh1VGPAxgBilqo_Ii57JYXk"
query = input("Enter a search term for images: ")
url = f"https://api.unsplash.com/search/photos?query={query}&client_id={ACCESS_KEY}"
params = {
    "query": query,
    "client_id": ACCESS_KEY,
    "per_page": 5
}
response = requests.get(url, params=params)
data = response.json()
print(f"\n=====Unsplash Image Search Results for '{query}'=====")
for image in data["results"]:
    print("Image URL:", image["urls"]["regular"])
    print("Photographer:", image["user"]["name"])
    print("Description:", image.get("description", "N/A"))
    print("-" * 40)